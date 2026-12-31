#!/usr/bin/env python3
import sqlite3
import json

def view_missions():
    conn = sqlite3.connect('missions.db')
    cursor = conn.cursor()
    
    # Compter le total
    cursor.execute("SELECT COUNT(*) FROM missions")
    total = cursor.fetchone()[0]
    
    # Récupérer toutes les missions triées par prix décroissant
    cursor.execute('''
        SELECT title, platform, estimated_pay, currency, duration, 
               skills, description, client_rating, location, url, posted_date
        FROM missions 
        ORDER BY estimated_pay DESC
    ''')
    
    missions = cursor.fetchall()
    conn.close()
    
    print("\n" + "="*70)
    print(f"   📊 CATALOGUE MISSIONS HUNTER - {total} MISSIONS DISPONIBLES")
    print("="*70)
    
    # Calculer la valeur totale
    total_value = sum(m[2] for m in missions)
    avg_value = total_value / len(missions) if missions else 0
    
    print(f"\n💰 VALEUR TOTALE POTENTIELLE: ${total_value:,.2f}")
    print(f"📈 MOYENNE PAR MISSION: ${avg_value:,.2f}")
    print(f"🎯 PLUS HAUTE RÉMUNÉRATION: ${max(m[2] for m in missions):,.2f}")
    
    print("\n" + "-"*70)
    
    for i, mission in enumerate(missions, 1):
        title, platform, pay, currency, duration, skills_json, desc, rating, location, url, date = mission
        skills = json.loads(skills_json)
        
        print(f"\n{i}. {title}")
        print(f"   💵 Prix: ${pay:,.2f} {currency}")
        print(f"   🌐 Plateforme: {platform}")
        print(f"   ⏱️ Durée: {duration}")
        print(f"   🛠️ Compétences: {', '.join(skills[:4])}")
        print(f"   ⭐ Rating Client: {rating}/5.0")
        print(f"   🌍 Localisation: {location}")
        print(f"   📅 Publiée: {date}")
        print(f"   🔗 URL: {url}")
        print(f"   {'─'*65}")
    
    print(f"\n{'='*70}")
    print("✅ Toutes les missions sont stockées localement dans missions.db")
    print("💡 Vous pouvez consulter ce catalogue SANS connexion internet!")
    print(f"{'='*70}\n")

if __name__ == '__main__':
    view_missions()