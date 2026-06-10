import sqlite3

def init_db():
    conn = sqlite3.connect('worldcup.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS teams (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS matches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            team1 TEXT NOT NULL,
            team2 TEXT NOT NULL,
            match_time TEXT NOT NULL,
            venue TEXT NOT NULL,
            match_stage TEXT NOT NULL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reminders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            match_id INTEGER,
            email TEXT NOT NULL,
            triggered INTEGER DEFAULT 0,
            FOREIGN KEY(match_id) REFERENCES matches(id)
        )
    ''')

    cursor.execute("DELETE FROM teams")
    cursor.execute("DELETE FROM matches")
    cursor.execute("DELETE FROM reminders")

    teams_with_flags = [
        '🇲🇽 Mexico', '🇿🇦 South Africa', '🇰🇷 South Korea', '🇨🇿 Czechia', '🇨🇦 Canada', '🇧🇦 Bosnia', 
        '🇺🇸 USA', '🇵🇾 Paraguay', '🇶🇦 Qatar', '🇨🇭 Switzerland', '🇧🇷 Brazil', '🇲🇦 Morocco', 
        '🇭🇹 Haiti', '🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scotland', '🇦🇺 Australia', '🇹🇷 Türkiye', '🇩🇪 Germany', '🇨🇼 Curaçao', 
        '🇳🇱 Netherlands', '🇯🇵 Japan', '🇨🇮 Ivory Coast', '🇪🇨 Ecuador', '🇸🇪 Sweden', '🇹🇳 Tunisia', 
        '🇪🇸 Spain', '🇨🇻 Cape Verde', '🇧🇪 Belgium', '🇪🇬 Egypt', '🇸🇦 Saudi Arabia', '🇺🇾 Uruguay', 
        '🇮🇷 Iran', '🇳🇿 New Zealand', '🇫🇷 France', '🇸🇳 Senegal', '🇮🇶 Iraq', '🇳🇴 Norway', 
        '🇦🇷 Argentina', '🇩🇿 Algeria', '🇦🇹 Austria', '🇯🇴 Jordan', '🇵🇹 Portugal', '🇨🇩 Congo DR', 
        '🏴󠁧󠁢󠁥󠁮󠁧󠁿 England', '🇭🇷 Croatia', '🇬🇭 Ghana', '🇵🇦 Panama', '🇺🇿 Uzbekistan', '🇨🇴 Colombia'
    ]
    cursor.executemany("INSERT INTO teams (name) VALUES (?)", [(team,) for team in teams_with_flags])

    matches = [
        # Friday 12 June 2026
        ('🇲🇽 Mexico', '🇿🇦 South Africa', '2026-06-12 01:00:00', 'Mexico City Stadium', 'Group A'),
        ('🇰🇷 South Korea', '🇨🇿 Czechia', '2026-06-12 08:00:00', 'Guadalajara Stadium', 'Group A'),
        # Saturday 13 June 2026
        ('🇨🇦 Canada', '🇧🇦 Bosnia', '2026-06-13 01:00:00', 'Toronto Stadium', 'Group B'),
        ('🇺🇸 USA', '🇵🇾 Paraguay', '2026-06-13 07:00:00', 'Los Angeles Stadium', 'Group D'),
        # Sunday 14 June 2026
        ('🇶🇦 Qatar', '🇨🇭 Switzerland', '2026-06-14 01:00:00', 'San Francisco Bay Area Stadium', 'Group B'),
        ('🇧🇷 Brazil', '🇲🇦 Morocco', '2026-06-14 04:00:00', 'New York/New Jersey Stadium', 'Group C'),
        ('🇭🇹 Haiti', '🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scotland', '2026-06-14 07:00:00', 'Boston Stadium', 'Group C'),
        ('🇦🇺 Australia', '🇹🇷 Türkiye', '2026-06-14 10:00:00', 'BC Place Vancouver', 'Group D'),
        ('🇩🇪 Germany', '🇨🇼 Curaçao', '2026-06-14 23:00:00', 'Houston Stadium', 'Group E'),
        # Monday 15 June 2026
        ('🇳🇱 Netherlands', '🇯🇵 Japan', '2026-06-15 02:00:00', 'Dallas Stadium', 'Group F'),
        ('🇨🇮 Ivory Coast', '🇪🇨 Ecuador', '2026-06-15 05:00:00', 'Philadelphia Stadium', 'Group E'),
        ('🇸🇪 Sweden', '🇹🇳 Tunisia', '2026-06-15 08:00:00', 'Monterrey Stadium', 'Group F'),
        ('🇪🇸 Spain', '🇨🇻 Cape Verde', '2026-06-15 22:00:00', 'Atlanta Stadium', 'Group H'),
        # Tuesday 16 June 2026
        ('🇧🇪 Belgium', '🇪🇬 Egypt', '2026-06-16 01:00:00', 'Seattle Stadium', 'Group G'),
        ('🇸🇦 Saudi Arabia', '🇺🇾 Uruguay', '2026-06-16 04:00:00', 'Miami Stadium', 'Group H'),
        ('🇮🇷 Iran', '🇳🇿 New Zealand', '2026-06-16 07:00:00', 'Los Angeles Stadium', 'Group G'),
        # Wednesday 17 June 2026
        ('🇫🇷 France', '🇸🇳 Senegal', '2026-06-17 01:00:00', 'New York/New Jersey Stadium', 'Group I'),
        ('🇮🇶 Iraq', '🇳🇴 Norway', '2026-06-17 04:00:00', 'Boston Stadium', 'Group I'),
        ('🇦🇷 Argentina', '🇩🇿 Algeria', '2026-06-17 07:00:00', 'Kansas City Stadium', 'Group J'),
        ('🇦🇹 Austria', '🇯🇴 Jordan', '2026-06-17 10:00:00', 'San Francisco Bay Area Stadium', 'Group J'),
        ('🇵🇹 Portugal', '🇨🇩 Congo DR', '2026-06-17 23:00:00', 'Houston Stadium', 'Group K'),
        # Thursday 18 June 2026
        ('🏴󠁧󠁢󠁥󠁮󠁧󠁿 England', '🇭🇷 Croatia', '2026-06-18 02:00:00', 'Dallas Stadium', 'Group L'),
        ('🇬🇭 Ghana', '🇵🇦 Panama', '2026-06-18 05:00:00', 'Toronto Stadium', 'Group L'),
        ('🇺🇿 Uzbekistan', '🇨🇴 Colombia', '2026-06-18 08:00:00', 'Mexico City Stadium', 'Group K'),
        ('🇨🇿 Czechia', '🇿🇦 South Africa', '2026-06-18 22:00:00', 'Atlanta Stadium', 'Group A'),
        # Friday 19 June 2026
        ('🇨🇭 Switzerland', '🇧🇦 Bosnia', '2026-06-19 01:00:00', 'Los Angeles Stadium', 'Group B'),
        ('🇨🇦 Canada', '🇶🇦 Qatar', '2026-06-19 04:00:00', 'BC Place Vancouver', 'Group B'),
        ('🇲🇽 Mexico', '🇰🇷 South Korea', '2026-06-19 07:00:00', 'Guadalajara Stadium', 'Group A'),
        # Saturday 20 June 2026
        ('🇺🇸 USA', '🇦🇺 Australia', '2026-06-20 01:00:00', 'Seattle Stadium', 'Group D'),
        ('🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scotland', '🇲🇦 Morocco', '2026-06-20 04:00:00', 'Boston Stadium', 'Group C'),
        ('🇧🇷 Brazil', '🇭🇹 Haiti', '2026-06-20 06:30:00', 'Philadelphia Stadium', 'Group C'),
        ('🇹🇷 Türkiye', '🇵🇾 Paraguay', '2026-06-20 09:00:00', 'San Francisco Bay Area Stadium', 'Group D'),
        ('🇳🇱 Netherlands', '🇸🇪 Sweden', '2026-06-20 23:00:00', 'Houston Stadium', 'Group F'),
        # Sunday 21 June 2026
        ('🇩🇪 Germany', '🇨🇮 Ivory Coast', '2026-06-21 02:00:00', 'Toronto Stadium', 'Group E'),
        ('🇪🇨 Ecuador', '🇨🇼 Curaçao', '2026-06-21 06:00:00', 'Kansas City Stadium', 'Group E'),
        ('🇹🇳 Tunisia', '🇯🇵 Japan', '2026-06-21 10:00:00', 'Monterrey Stadium', 'Group F'),
        ('🇪🇸 Spain', '🇸🇦 Saudi Arabia', '2026-06-21 22:00:00', 'Atlanta Stadium', 'Group H'),
        # Monday 22 June 2026
        ('🇧🇪 Belgium', '🇮🇷 Iran', '2026-06-22 01:00:00', 'Los Angeles Stadium', 'Group G'),
        ('🇺🇾 Uruguay', '🇨🇻 Cape Verde', '2026-06-22 04:00:00', 'Miami Stadium', 'Group H'),
        ('🇳🇿 New Zealand', '🇪🇬 Egypt', '2026-06-22 07:00:00', 'BC Place Vancouver', 'Group G'),
        ('🇦🇷 Argentina', '🇦🇹 Austria', '2026-06-22 23:00:00', 'Dallas Stadium', 'Group J'),
        # Tuesday 23 June 2026
        ('🇫🇷 France', '🇮🇶 Iraq', '2026-06-23 03:00:00', 'Philadelphia Stadium', 'Group I'),
        ('🇳🇴 Norway', '🇸🇳 Senegal', '2026-06-23 06:00:00', 'New York/New Jersey Stadium', 'Group I'),
        ('🇯🇴 Jordan', '🇩🇿 Algeria', '2026-06-23 09:00:00', 'San Francisco Bay Area Stadium', 'Group J'),
        ('🇵🇹 Portugal', '🇺🇿 Uzbekistan', '2026-06-23 23:00:00', 'Houston Stadium', 'Group K'),
        # Wednesday 24 June 2026
        ('🏴󠁧󠁢󠁥󠁮󠁧󠁿 England', '🇬🇭 Ghana', '2026-06-24 02:00:00', 'Boston Stadium', 'Group L'),
        ('🇵🇦 Panama', '🇭🇷 Croatia', '2026-06-24 05:00:00', 'Toronto Stadium', 'Group L'),
        ('🇨🇴 Colombia', '🇨🇩 Congo DR', '2026-06-24 08:00:00', 'Guadalajara Stadium', 'Group K'),
        # Thursday 25 June 2026
        ('🇨🇭 Switzerland', '🇨🇦 Canada', '2026-06-25 01:00:00', 'BC Place Vancouver', 'Group B'),
        ('🇧🇦 Bosnia', '🇶🇦 Qatar', '2026-06-25 01:00:00', 'Seattle Stadium', 'Group B'),
        ('🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scotland', '🇧🇷 Brazil', '2026-06-25 04:00:00', 'Miami Stadium', 'Group C'),
        ('🇲🇦 Morocco', '🇭🇹 Haiti', '2026-06-25 04:00:00', 'Atlanta Stadium', 'Group C'),
        ('🇨🇿 Czechia', '🇲🇽 Mexico', '2026-06-25 07:00:00', 'Mexico City Stadium', 'Group A'),
        ('🇿🇦 South Africa', '🇰🇷 South Korea', '2026-06-25 07:00:00', 'Monterrey Stadium', 'Group A'),
        # Friday 26 June 2026
        ('🇨🇼 Curaçao', '🇨🇮 Ivory Coast', '2026-06-26 02:00:00', 'Philadelphia Stadium', 'Group E'),
        ('🇪🇨 Ecuador', '🇩🇪 Germany', '2026-06-26 02:00:00', 'New York/New Jersey Stadium', 'Group E'),
        ('🇯🇵 Japan', '🇸🇪 Sweden', '2026-06-26 05:00:00', 'Dallas Stadium', 'Group F'),
        ('🇹🇳 Tunisia', '🇳🇱 Netherlands', '2026-06-26 05:00:00', 'Kansas City Stadium', 'Group F'),
        ('🇹🇷 Türkiye', '🇺🇸 USA', '2026-06-26 08:00:00', 'Los Angeles Stadium', 'Group D'),
        ('🇵🇾 Paraguay', '🇦🇺 Australia', '2026-06-26 08:00:00', 'San Francisco Bay Area Stadium', 'Group D'),
        # Saturday 27 June 2026
        ('🇳🇴 Norway', '🇫🇷 France', '2026-06-27 01:00:00', 'Boston Stadium', 'Group I'),
        ('🇸🇳 Senegal', '🇮🇶 Iraq', '2026-06-27 01:00:00', 'Toronto Stadium', 'Group I'),
        ('🇨🇻 Cape Verde', '🇸🇦 Saudi Arabia', '2026-06-27 06:00:00', 'Houston Stadium', 'Group H'),
        ('🇺🇾 Uruguay', '🇪🇸 Spain', '2026-06-27 06:00:00', 'Guadalajara Stadium', 'Group H'),
        ('🇪🇬 Egypt', '🇮🇷 Iran', '2026-06-27 09:00:00', 'Seattle Stadium', 'Group G'),
        ('🇳🇿 New Zealand', '🇧🇪 Belgium', '2026-06-27 09:00:00', 'BC Place Vancouver', 'Group G'),
        # Sunday 28 June 2026
        ('🇵🇦 Panama', '🏴󠁧󠁢󠁥󠁮󠁧󠁿 England', '2026-06-28 03:00:00', 'New York/New Jersey Stadium', 'Group L'),
        ('🇭🇷 Croatia', '🇬🇭 Ghana', '2026-06-28 03:00:00', 'Philadelphia Stadium', 'Group L'),
        ('🇨🇴 Colombia', '🇵🇹 Portugal', '2026-06-28 05:30:00', 'Miami Stadium', 'Group K'),
        ('🇨🇩 Congo DR', '🇺🇿 Uzbekistan', '2026-06-28 05:30:00', 'Atlanta Stadium', 'Group K'),
        ('🇩🇿 Algeria', '🇦🇹 Austria', '2026-06-28 08:00:00', 'Kansas City Stadium', 'Group J'),
        ('🇯🇴 Jordan', '🇦🇷 Argentina', '2026-06-28 08:00:00', 'Dallas Stadium', 'Group J'),
        
        # Round of 32
        ('❓ 2A', '❓ 2B', '2026-06-29 01:00:00', 'Los Angeles Stadium', 'Round of 32'),
        ('❓ 1C', '❓ 2F', '2026-06-29 23:00:00', 'Houston Stadium', 'Round of 32'),
        ('❓ 1E', '❓ 3ABCDF', '2026-06-30 02:30:00', 'Boston Stadium', 'Round of 32'),
        ('❓ 1F', '❓ 2C', '2026-06-30 07:00:00', 'Monterrey Stadium', 'Round of 32'),
        ('❓ 2E', '❓ 2I', '2026-06-30 23:00:00', 'Dallas Stadium', 'Round of 32'),
        ('❓ 1I', '❓ 3CDFGH', '2026-07-01 03:00:00', 'New York/New Jersey Stadium', 'Round of 32'),
        ('❓ 1A', '❓ 3CEFHI', '2026-07-01 07:00:00', 'Mexico City Stadium', 'Round of 32'),
        ('❓ 1L', '❓ 3EHIJK', '2026-07-01 22:00:00', 'Atlanta Stadium', 'Round of 32'),
        ('❓ 1G', '❓ 3AEHIJ', '2026-07-02 02:00:00', 'Seattle Stadium', 'Round of 32'),
        ('❓ 1D', '❓ 3BEFIJ', '2026-07-02 06:00:00', 'San Francisco Bay Area Stadium', 'Round of 32'),
        ('❓ 1H', '❓ 2J', '2026-07-03 01:00:00', 'Los Angeles Stadium', 'Round of 32'),
        ('❓ 2K', '❓ 2L', '2026-07-03 05:00:00', 'Toronto Stadium', 'Round of 32'),
        ('❓ 1B', '❓ 3EFGIJ', '2026-07-03 09:00:00', 'BC Place Vancouver', 'Round of 32'),
        ('❓ 2D', '❓ 2G', '2026-07-04 00:00:00', 'Dallas Stadium', 'Round of 32'),
        ('❓ 1J', '❓ 2H', '2026-07-04 04:00:00', 'Miami Stadium', 'Round of 32'),
        ('❓ 1K', '❓ 3DEIJL', '2026-07-04 07:30:00', 'Kansas City Stadium', 'Round of 32'),

        # Round of 16
        ('❓ W73', '❓ W75', '2026-07-04 23:00:00', 'Houston Stadium', 'Round of 16'),
        ('❓ W74', '❓ W77', '2026-07-05 03:00:00', 'Philadelphia Stadium', 'Round of 16'),
        ('❓ W76', '❓ W78', '2026-07-06 02:00:00', 'New York/New Jersey Stadium', 'Round of 16'),
        ('❓ W79', '❓ W80', '2026-07-06 06:00:00', 'Mexico City Stadium', 'Round of 16'),
        ('❓ W83', '❓ W84', '2026-07-07 01:00:00', 'Dallas Stadium', 'Round of 16'),
        ('❓ W81', '❓ W82', '2026-07-07 06:00:00', 'Seattle Stadium', 'Round of 16'),
        ('❓ W86', '❓ W88', '2026-07-07 22:00:00', 'Atlanta Stadium', 'Round of 16'),
        ('❓ W85', '❓ W87', '2026-07-08 02:00:00', 'BC Place Vancouver', 'Round of 16'),

        # Quarter-final
        ('❓ W89', '❓ W90', '2026-07-10 02:00:00', 'Boston Stadium', 'Quarter-final'),
        ('❓ W93', '❓ W94', '2026-07-11 01:00:00', 'Los Angeles Stadium', 'Quarter-final'),
        ('❓ W91', '❓ W92', '2026-07-12 03:00:00', 'Miami Stadium', 'Quarter-final'),
        ('❓ W95', '❓ W96', '2026-07-12 07:00:00', 'Kansas City Stadium', 'Quarter-final'),

        # Semi-final
        ('❓ W97', '❓ W98', '2026-07-15 01:00:00', 'Dallas Stadium', 'Semi-final'),
        ('❓ W99', '❓ W100', '2026-07-16 01:00:00', 'Atlanta Stadium', 'Semi-final'),

        # Play-off for third place
        ('❓ RU101', '❓ RU102', '2026-07-19 03:00:00', 'Miami Stadium', 'Play-off for third place'),

        # Final
        ('❓ W101', '❓ W102', '2026-07-20 01:00:00', 'New York/New Jersey Stadium', 'Final')
    ]

    cursor.executemany("INSERT INTO matches (team1, team2, match_time, venue, match_stage) VALUES (?, ?, ?, ?, ?)", matches)
    conn.commit()
    conn.close()
    print("Database updated! 104 exact matches properly mapped and timed to your provided schedule.")

if __name__ == '__main__':
    init_db()