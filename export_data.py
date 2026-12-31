import sqlite3
import json

conn = sqlite3.connect('missions.db')
cursor = conn.cursor()
cursor.execute("SELECT * FROM missions ORDER BY estimated_pay DESC")
rows = cursor.fetchall()

missions = []
for row in rows:
    missions.append({
        'title': row[1], 'platform': row[2], 'pay': row[3], 
        'skills': json.loads(row[6]), 'desc': row[7]
    })

with open('data.js', 'w') as f:
    f.write(f'const missionsData = {json.dumps(missions, indent=4)};')

print("✅ Fichier data.js créé avec vos missions !")
conn.close()