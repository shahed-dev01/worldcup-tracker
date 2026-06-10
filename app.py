import sqlite3
import requests
import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import Flask, render_template, jsonify, request
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timedelta

app = Flask(__name__)

SENDER_EMAIL = "shahedrahman11270050@gmail.com"
SENDER_PASSWORD = "utsu shxj qxoq xmvi" 
SERPER_API_KEY = "e9764100d15159486b1274858a47219e534f0091"

def get_db_connection():
    conn = sqlite3.connect('worldcup.db')
    conn.row_factory = sqlite3.Row
    return conn

def send_real_email(recipient_email, match_stage, team1, team2, venue, match_time):
    if SENDER_EMAIL == "your_gmail_here@gmail.com" or SENDER_PASSWORD == "your_16_character_app_password_here":
        print("⚠️ Email skipped: Setup your real SENDER_EMAIL and SENDER_PASSWORD first.")
        return

    try:
        msg = MIMEMultipart()
        msg['From'] = SENDER_EMAIL
        msg['To'] = recipient_email
        msg['Subject'] = f"🔔 World Cup Alert: {team1} vs {team2} starts in 30 minutes!"

        body = f"Hello Football Fan!\n\n" \
               f"Your selected match is kicking off very soon!\n\n" \
               f"🏆 Stage: {match_stage}\n" \
               f"🔥 Matchup: {team1} VS {team2}\n" \
               f"🏟️ Venue: {venue}\n" \
               f"🕒 Time: {match_time} (Bangladesh Standard Time)\n\n" \
               f"Get the snacks ready and enjoy the match!"

        msg.attach(MIMEText(body, 'plain', 'utf-8'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, recipient_email, msg.as_string())
        server.quit()
        
        print(f"✅ Real notification email successfully delivered to: {recipient_email}")
    except Exception as e:
        print(f"❌ Failed to dispatch email to {recipient_email}. Error stack: {e}")

def check_and_send_reminders():
    conn = get_db_connection()
    cursor = conn.cursor()
    now = datetime.now()
    lower_bound = (now + timedelta(minutes=29)).strftime('%Y-%m-%d %H:%M:%S')
    upper_bound = (now + timedelta(minutes=31)).strftime('%Y-%m-%d %H:%M:%S')

    cursor.execute('''
        SELECT r.id, r.email, m.team1, m.team2, m.match_time, m.venue, m.match_stage 
        FROM reminders r
        JOIN matches m ON r.match_id = m.id
        WHERE m.match_time BETWEEN ? AND ? AND r.triggered = 0
    ''', (lower_bound, upper_bound))
    
    reminders = cursor.fetchall()
    for r in reminders:
        print("\n" + "="*65)
        print(f"🚀 [TRIGGERING REAL EMAIL DELIVERY] Sending To: {r['email']}")
        print("="*65 + "\n")
        
        send_real_email(
            recipient_email=r['email'],
            match_stage=r['match_stage'],
            team1=r['team1'],
            team2=r['team2'],
            venue=r['venue'],
            match_time=r['match_time']
        )
        
        cursor.execute("UPDATE reminders SET triggered = 1 WHERE id = ?", (r['id'],))
        
    conn.commit()
    conn.close()

scheduler = BackgroundScheduler()
scheduler.add_job(func=check_and_send_reminders, trigger="interval", seconds=60)
scheduler.start()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/teams', methods=['GET'])
def get_teams():
    conn = get_db_connection()
    teams = conn.execute('SELECT * FROM teams').fetchall()
    conn.close()
    return jsonify([dict(team) for team in teams])

@app.route('/api/matches/<team_name>', methods=['GET'])
def get_matches(team_name):
    conn = get_db_connection()
    db_matches = conn.execute('''
        SELECT * FROM matches 
        WHERE team1 = ? OR team2 = ? ORDER BY match_time ASC
    ''', (team_name, team_name)).fetchall()
    conn.close()
    
    matches_list = [dict(match) for match in db_matches]
    live_updates = []
    
    if SERPER_API_KEY and SERPER_API_KEY != "YOUR_SERPER_API_KEY_HERE":
        try:
            url = "https://google.serper.dev/search"
            clean_team_name = team_name.split(' ')[1] if ' ' in team_name else team_name
            payload = json.dumps({"q": f"{clean_team_name} matches schedule FIFA World Cup 2026"})
            headers = {'X-API-KEY': SERPER_API_KEY, 'Content-Type': 'application/json'}
            response = requests.post(url, headers=headers, data=payload, timeout=5)
            if response.status_code == 200:
                search_results = response.json()
                if "organic" in search_results:
                    for item in search_results["organic"][:3]:
                        live_updates.append({
                            "title": item.get("title"),
                            "snippet": item.get("snippet"),
                            "link": item.get("link")
                        })
        except Exception as e:
            print(f"Serper API Error: {e}")

    return jsonify({
        "database_matches": matches_list,
        "live_google_data": live_updates
    })

@app.route('/api/remind', methods=['POST'])
def set_reminder():
    data = request.json
    match_id = data.get('match_id')
    email = data.get('email')
    
    if not match_id or not email:
        return jsonify({'status': 'error', 'message': 'Please provide all details!'}), 400
        
    conn = get_db_connection()
    conn.execute('INSERT INTO reminders (match_id, email) VALUES (?, ?)', (match_id, email))
    conn.commit()
    conn.close()
    
    return jsonify({'status': 'success', 'message': 'Reminder set successfully! An actual email alert will hit your inbox 30 minutes before kickoff.'})

if __name__ == '__main__':
    try:
        app.run(debug=True, use_reloader=False)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()