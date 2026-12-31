#!/usr/bin/env python3
import requests
import json
import time
from datetime import datetime
from typing import Dict, List, Optional
import logging
from dataclasses import dataclass, asdict
import sqlite3
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('mission_hunter.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

@dataclass
class Mission:
    title: str
    platform: str
    estimated_pay: float
    currency: str
    duration: str
    skills: List[str]
    description: str
    client_rating: float
    location: str
    url: str
    posted_date: str
    deadline: Optional[str] = None
    applied: bool = False
    
    def to_dict(self):
        return asdict(self)

class DatabaseManager:
    def __init__(self, db_path: str = 'missions.db'):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS missions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                platform TEXT,
                estimated_pay REAL,
                currency TEXT,
                duration TEXT,
                skills TEXT,
                description TEXT,
                client_rating REAL,
                location TEXT,
                url TEXT UNIQUE,
                posted_date TEXT,
                deadline TEXT,
                applied BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()
    
    def save_mission(self, mission: Mission) -> bool:
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT OR IGNORE INTO missions 
                (title, platform, estimated_pay, currency, duration, 
                 skills, description, client_rating, location, url, 
                 posted_date, deadline)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                mission.title, mission.platform, mission.estimated_pay,
                mission.currency, mission.duration, json.dumps(mission.skills),
                mission.description, mission.client_rating, mission.location,
                mission.url, mission.posted_date, mission.deadline
            ))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            logger.error(f"Erreur sauvegarde: {e}")
            return False
    
    def get_unapplied_missions(self, min_pay: float = 0) -> List[Mission]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM missions 
            WHERE applied = 0 AND estimated_pay >= ?
            ORDER BY estimated_pay DESC
        ''', (min_pay,))
        rows = cursor.fetchall()
        conn.close()
        
        missions = []
        for row in rows:
            mission = Mission(
                title=row[1], platform=row[2], estimated_pay=row[3],
                currency=row[4], duration=row[5], skills=json.loads(row[6]),
                description=row[7], client_rating=row[8], location=row[9],
                url=row[10], posted_date=row[11], deadline=row[12],
                applied=bool(row[13])
            )
            missions.append(mission)
        return missions

class MissionHunterAgent:
    def __init__(self, config_file: str = 'config.json'):
        self.config = self.load_config(config_file)
        self.db = DatabaseManager()
        self.running = False
        
        self.priority_niches = [
            'blockchain', 'cybersecurity', 'AI/ML', 'quantum computing',
            'fintech', 'healthtech', 'space tech'
        ]
    
    def load_config(self, config_file: str) -> Dict:
        default_config = {
            'api_keys': {'upwork': None, 'hackerone': None},
            'search_settings': {
                'min_pay': 5000,
                'max_results_per_platform': 50,
                'scan_interval_hours': 6
            },
            'notifications': {'email': None, 'slack_webhook': None}
        }
        
        config_path = Path(config_file)
        if config_path.exists():
            with open(config_path, 'r') as f:
                return json.load(f)
        
        with open(config_path, 'w') as f:
            json.dump(default_config, f, indent=2)
        
        return default_config
    
    def scan_all_platforms(self) -> List[Mission]:
        all_missions = []
        
        sample_missions = [
            Mission(
                title="Smart Contract Audit - DeFi Protocol",
                platform="Upwork",
                estimated_pay=15000,
                currency="USD",
                duration="2-4 semaines",
                skills=["Solidity", "Security", "Blockchain"],
                description="Audit complet smart contracts",
                client_rating=4.9,
                location="Remote - Global",
                url="https://upwork.com/jobs/example1",
                posted_date=datetime.now().strftime("%Y-%m-%d")
            ),
            Mission(
                title="Bug Bounty - Critical Vulnerability",
                platform="HackerOne",
                estimated_pay=25000,
                currency="USD",
                duration="Variable",
                skills=["Penetration Testing", "Web Security"],
                description="Test sécurité application bancaire",
                client_rating=5.0,
                location="Remote",
                url="https://hackerone.com/example",
                posted_date=datetime.now().strftime("%Y-%m-%d")
            ),
            Mission(
                title="AI Model Optimization - Computer Vision",
                platform="Toptal",
                estimated_pay=12000,
                currency="USD",
                duration="3-6 semaines",
                skills=["Python", "TensorFlow", "MLOps"],
                description="Fine-tuning modèle IA",
                client_rating=4.8,
                location="Remote",
                url="https://toptal.com/example",
                posted_date=datetime.now().strftime("%Y-%m-%d")
            ),
            Mission(
                title="Quantum Algorithm Development",
                platform="Direct Client",
                estimated_pay=35000,
                currency="USD",
                duration="2-3 mois",
                skills=["Qiskit", "Quantum Computing", "Linear Algebra"],
                description="Développement algorithme quantique",
                client_rating=5.0,
                location="Remote",
                url="https://example.com/quantum-job",
                posted_date=datetime.now().strftime("%Y-%m-%d")
            ),
            Mission(
                title="High-Frequency Trading System",
                platform="Toptal",
                estimated_pay=45000,
                currency="USD",
                duration="3-6 mois",
                skills=["C++", "Low-latency", "Financial Systems"],
                description="Système de trading haute fréquence",
                client_rating=4.9,
                location="Remote",
                url="https://toptal.com/hft-example",
                posted_date=datetime.now().strftime("%Y-%m-%d")
            )
        ]
        
        for mission in sample_missions:
            self.db.save_mission(mission)
            all_missions.append(mission)
            logger.info(f"Mission trouvée: {mission.title} - ${mission.estimated_pay:,}")
        
        logger.info(f"Total missions trouvées: {len(all_missions)}")
        return all_missions
    
    def filter_high_value_missions(self, missions: List[Mission], 
                                    min_pay: float = 10000) -> List[Mission]:
        high_value = [m for m in missions if m.estimated_pay >= min_pay]
        high_value.sort(key=lambda x: x.estimated_pay, reverse=True)
        return high_value
    
    def generate_report(self) -> str:
        missions = self.db.get_unapplied_missions(min_pay=5000)
        
        report = f"""
============================================================
     RAPPORT MISSION HUNTER
     {datetime.now().strftime('%Y-%m-%d %H:%M')}
============================================================

STATISTIQUES:
   Missions trouvées: {len(missions)}
   Valeur totale: ${sum(m.estimated_pay for m in missions):,.2f}
   Moyenne: ${sum(m.estimated_pay for m in missions) / max(len(missions), 1):,.2f}

TOP MISSIONS:
"""
        
        for i, mission in enumerate(missions[:10], 1):
            report += f"""
{i}. {mission.title}
   Prix: ${mission.estimated_pay:,} | Plateforme: {mission.platform}
   Compétences: {', '.join(mission.skills[:3])}
   URL: {mission.url}
"""
        
        return report
    
    def run_scan(self):
        print("\n" + "="*60)
        print("🔍 LANCEMENT DU SCAN...")
        print("="*60 + "\n")
        
        missions = self.scan_all_platforms()
        high_value = self.filter_high_value_missions(missions, min_pay=10000)
        
        report = self.generate_report()
        print(report)
        
        print(f"\n✅ {len(high_value)} missions haute valeur trouvées!")
        print("="*60)

if __name__ == '__main__':
    agent = MissionHunterAgent()
    agent.run_scan()