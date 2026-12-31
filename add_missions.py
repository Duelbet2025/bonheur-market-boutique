#!/usr/bin/env python3
import sqlite3
import json
from datetime import datetime, timedelta
import random

def add_sample_missions():
    conn = sqlite3.connect('missions.db')
    cursor = conn.cursor()
    
    missions = [
        # BLOCKCHAIN & SMART CONTRACTS
        ("Smart Contract Audit - DeFi Lending Protocol", "Upwork", 18000, "USD", "3-4 semaines", '["Solidity", "Security", "DeFi"]', "Audit sécurité complet pour protocole de prêt décentralisé", 4.9, "Remote - Global", "https://upwork.com/jobs/defi-audit-1", "2026-12-28"),
        ("NFT Marketplace Smart Contract Dev", "Toptal", 22000, "USD", "1-2 mois", '["Solidity", "React", "Web3.js"]', "Développement smart contracts pour marketplace NFT premium", 5.0, "Remote", "https://toptal.com/nft-marketplace", "2026-12-27"),
        ("DAO Governance System Development", "CryptoJobs", 28000, "USD", "2-3 mois", '["Solidity", "Governance", "Tokenomics"]', "Création système de gouvernance DAO complet", 4.8, "Remote", "https://cryptojobs.com/dao-gov", "2026-12-26"),
        ("Layer 2 Scaling Solution Implementation", "Direct Client", 45000, "USD", "3-6 mois", '["Rust", "ZK-Rollups", "Ethereum"]', "Implémentation solution Layer 2 pour scaling blockchain", 5.0, "Remote", "https://example.com/layer2", "2026-12-25"),
        ("Cross-Chain Bridge Security Audit", "CertiK", 35000, "USD", "4-6 semaines", '["Solidity", "Bridge Security", "Multi-chain"]', "Audit sécurité pont inter-chaînes critique", 4.9, "Remote", "https://certik.com/bridge-audit", "2026-12-24"),
        
        # CYBERSECURITY & BUG BOUNTIES
        ("Critical Bug Bounty - Banking App", "HackerOne", 30000, "USD", "Variable", '["Penetration Testing", "Mobile Security", "API"]', "Découverte vulnérabilité critique application bancaire", 5.0, "Remote", "https://hackerone.com/bank-bug", "2026-12-29"),
        ("Enterprise Network Penetration Test", "Bugcrowd", 20000, "USD", "2-3 semaines", '["Network Security", "Active Directory", "Cloud"]', "Test intrusion réseau entreprise Fortune 500", 4.8, "Remote", "https://bugcrowd.com/enterprise-pentest", "2026-12-28"),
        ("Web Application Security Assessment", "Synack", 15000, "USD", "1-2 semaines", '["OWASP", "Web Security", "Burp Suite"]', "Évaluation complète sécurité application web", 4.9, "Remote", "https://synack.com/web-assessment", "2026-12-27"),
        ("IoT Device Security Research", "Direct Client", 25000, "USD", "1-2 mois", '["Embedded Security", "Firmware", "Reverse Engineering"]', "Recherche vulnérabilités dispositifs IoT industriels", 5.0, "Remote", "https://example.com/iot-security", "2026-12-26"),
        ("Cloud Infrastructure Security Audit", "Upwork", 18000, "USD", "3-4 semaines", '["AWS", "Azure", "Security Compliance"]', "Audit sécurité infrastructure cloud multi-cloud", 4.7, "Remote", "https://upwork.com/cloud-security", "2026-12-25"),
        
        # AI & MACHINE LEARNING
        ("LLM Fine-tuning for Legal Domain", "Toptal", 32000, "USD", "2-3 mois", '["PyTorch", "Transformers", "NLP"]', "Fine-tuning modèle langage spécialisé droit", 5.0, "Remote", "https://toptal.com/llm-legal", "2026-12-29"),
        ("Computer Vision - Medical Imaging", "HealthTech Startup", 40000, "USD", "3-4 mois", '["TensorFlow", "Medical Imaging", "CNN"]', "Développement IA détection anomalies radiologiques", 4.9, "Remote", "https://example.com/medical-cv", "2026-12-28"),
        ("Recommendation System Optimization", "E-commerce Giant", 28000, "USD", "2-3 mois", '["Python", "Collaborative Filtering", "Deep Learning"]', "Optimisation système recommandation produits", 4.8, "Remote", "https://example.com/recommendation", "2026-12-27"),
        ("AI Chatbot Enterprise Integration", "Upwork", 15000, "USD", "1-2 mois", '["OpenAI API", "Python", "Integration"]', "Intégration chatbot IA plateforme enterprise", 4.7, "Remote", "https://upwork.com/chatbot-enterprise", "2026-12-26"),
        ("Autonomous Vehicle Perception System", "AutoTech Corp", 50000, "USD", "4-6 mois", '["Computer Vision", "Sensor Fusion", "Real-time Processing"]', "Développement système perception véhicule autonome", 5.0, "Remote", "https://example.com/autonomous-perception", "2026-12-25"),
        
        # QUANTUM COMPUTING
        ("Quantum Algorithm for Drug Discovery", "Pharma Research", 60000, "USD", "6-12 mois", '["Qiskit", "Quantum Chemistry", "Linear Algebra"]', "Développement algorithme quantique découverte médicaments", 5.0, "Remote", "https://example.com/quantum-drug", "2026-12-29"),
        ("Quantum Cryptography Implementation", "Financial Institution", 45000, "USD", "3-6 mois", '["Quantum Key Distribution", "Cryptography", "Python"]', "Implémentation cryptographie post-quantique", 4.9, "Remote", "https://example.com/quantum-crypto", "2026-12-28"),
        ("Quantum Machine Learning Research", "Research Lab", 38000, "USD", "4-6 mois", '["QML", "TensorFlow Quantum", "Research"]', "Recherche applications ML quantique", 5.0, "Remote", "https://example.com/qml-research", "2026-12-27"),
        
        # HIGH-FREQUENCY TRADING
        ("HFT Algorithm Development - Crypto", "Trading Firm", 55000, "USD", "3-6 mois", '["C++", "Low-latency", "Market Microstructure"]', "Développement algorithme trading haute fréquence crypto", 5.0, "Remote", "https://example.com/hft-crypto", "2026-12-29"),
        ("Market Making Bot Development", "Prop Trading", 42000, "USD", "2-4 mois", '["Python", "WebSocket", "Risk Management"]', "Création bot market making automatisé", 4.8, "Remote", "https://example.com/market-making", "2026-12-28"),
        ("Arbitrage Detection System", "Hedge Fund", 48000, "USD", "3-5 mois", '["Real-time Data", "Statistical Arbitrage", "C++"]', "Système détection opportunités arbitrage cross-exchange", 4.9, "Remote", "https://example.com/arbitrage", "2026-12-27"),
        
        # CUSTOM GPT & AI INTEGRATION
        ("Custom GPT for Customer Support", "SaaS Company", 20000, "USD", "1-2 mois", '["OpenAI API", "GPT Customization", "Integration"]', "Développement GPT personnalisé support client", 4.8, "Remote", "https://example.com/custom-gpt-support", "2026-12-29"),
        ("AI Workflow Automation System", "Enterprise", 25000, "USD", "2-3 mois", '["LangChain", "APIs", "Automation"]', "Automatisation workflows enterprise avec IA", 4.9, "Remote", "https://example.com/ai-workflow", "2026-12-28"),
        ("AI-Powered Document Analysis Tool", "Legal Tech", 22000, "USD", "2-3 mois", '["OCR", "NLP", "Document AI"]', "Outil analyse automatique documents juridiques", 4.7, "Remote", "https://example.com/doc-analysis", "2026-12-27"),
        
        # DATA SCIENCE
        ("Predictive Maintenance ML Model", "Manufacturing", 30000, "USD", "2-4 mois", '["Time Series", "Python", "Industrial IoT"]', "Modèle prédiction maintenance équipements industriels", 4.8, "Remote", "https://example.com/predictive-maintenance", "2026-12-29"),
        ("Customer Churn Prediction System", "Telecom", 26000, "USD", "2-3 mois", '["Classification", "Feature Engineering", "SQL"]', "Système prédiction attrition clients telecom", 4.7, "Remote", "https://example.com/churn-prediction", "2026-12-28"),
        ("Fraud Detection Real-time System", "Fintech", 35000, "USD", "3-4 mois", '["Anomaly Detection", "Streaming", "Machine Learning"]', "Système détection fraude temps réel transactions", 5.0, "Remote", "https://example.com/fraud-detection", "2026-12-27"),
        
        # SPACE TECH
        ("Satellite Image Analysis AI", "Space Company", 40000, "USD", "3-5 mois", '["Computer Vision", "Remote Sensing", "Python"]', "IA analyse images satellitaires surveillance terrestre", 4.9, "Remote", "https://example.com/satellite-ai", "2026-12-29"),
        ("Spacecraft Telemetry Processing", "NASA Contractor", 45000, "USD", "4-6 mois", '["Signal Processing", "Real-time Systems", "C++"]', "Traitement données télémétrie engin spatial", 5.0, "Remote", "https://example.com/spacecraft-telemetry", "2026-12-28"),
        
        # CLIMATE TECH
        ("Carbon Credit Verification Platform", "Climate Startup", 28000, "USD", "2-4 mois", '["Blockchain", "Environmental Data", "Verification"]', "Plateforme vérification crédits carbone transparente", 4.8, "Remote", "https://example.com/carbon-verification", "2026-12-29"),
        ("Renewable Energy Forecasting Model", "Energy Company", 32000, "USD", "3-4 mois", '["Time Series", "Weather Data", "Machine Learning"]', "Modèle prévision production énergie renouvelable", 4.9, "Remote", "https://example.com/renewable-forecast", "2026-12-28"),
        
        # DIGITAL FORENSICS
        ("Corporate Data Breach Investigation", "Law Firm", 35000, "USD", "1-2 mois", '["Digital Forensics", "Data Recovery", "Legal"]', "Enquête forensic suite violation données enterprise", 5.0, "Remote", "https://example.com/breach-investigation", "2026-12-29"),
        ("E-Discovery Platform Development", "Legal Tech", 30000, "USD", "3-4 mois", '["Data Processing", "Search", "Compliance"]', "Développement plateforme e-discovery litigation", 4.8, "Remote", "https://example.com/e-discovery", "2026-12-28"),
        
        # ADDITIONAL HIGH-VALUE MISSIONS
        ("AR/VR Training Simulation", "Enterprise", 38000, "USD", "3-5 mois", '["Unity", "Unreal Engine", "3D Modeling"]', "Simulation formation réalité virtuelle entreprise", 4.9, "Remote", "https://example.com/ar-vr-training", "2026-12-29"),
        ("Blockchain Supply Chain Tracking", "Logistics", 33000, "USD", "3-4 mois", '["Hyperledger", "IoT", "Supply Chain"]', "Système traçabilité supply chain blockchain", 4.8, "Remote", "https://example.com/supply-blockchain", "2026-12-28"),
        ("Voice AI Assistant Development", "Tech Startup", 27000, "USD", "2-3 mois", '["Speech Recognition", "NLP", "Python"]', "Développement assistant vocal IA personnalisé", 4.7, "Remote", "https://example.com/voice-ai", "2026-12-27"),
        ("Robotic Process Automation", "Banking", 24000, "USD", "2-3 mois", '["RPA", "Python", "Process Automation"]', "Automatisation processus bancaires répétitifs", 4.8, "Remote", "https://example.com/rpa-banking", "2026-12-26"),
        ("Edge AI Deployment for Manufacturing", "Industrial", 36000, "USD", "3-5 mois", '["Edge Computing", "TensorFlow Lite", "Embedded"]', "Déploiement IA edge usines manufacturing", 4.9, "Remote", "https://example.com/edge-ai", "2026-12-25")
    ]
    
    inserted = 0
    for mission in missions:
        try:
            cursor.execute('''
                INSERT OR IGNORE INTO missions 
                (title, platform, estimated_pay, currency, duration, 
                 skills, description, client_rating, location, url, posted_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', mission)
            inserted += 1
        except Exception as e:
            print(f"Erreur insertion: {e}")
    
    conn.commit()
    conn.close()
    
    print(f"\n✅ {inserted} missions ajoutées à la base de données!")
    print("📊 Total missions disponibles hors ligne: vérifiez avec 'view_missions.py'")

if __name__ == '__main__':
    add_sample_missions()