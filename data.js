const missionsData = [
    {
        "title": "Quantum Algorithm for Drug Discovery",
        "platform": "Pharma Research",
        "pay": 60000.0,
        "skills": [
            "Qiskit",
            "Quantum Chemistry",
            "Linear Algebra"
        ],
        "desc": "D\u00e9veloppement algorithme quantique d\u00e9couverte m\u00e9dicaments"
    },
    {
        "title": "HFT Algorithm Development - Crypto",
        "platform": "Trading Firm",
        "pay": 55000.0,
        "skills": [
            "C++",
            "Low-latency",
            "Market Microstructure"
        ],
        "desc": "D\u00e9veloppement algorithme trading haute fr\u00e9quence crypto"
    },
    {
        "title": "Autonomous Vehicle Perception System",
        "platform": "AutoTech Corp",
        "pay": 50000.0,
        "skills": [
            "Computer Vision",
            "Sensor Fusion",
            "Real-time Processing"
        ],
        "desc": "D\u00e9veloppement syst\u00e8me perception v\u00e9hicule autonome"
    },
    {
        "title": "Arbitrage Detection System",
        "platform": "Hedge Fund",
        "pay": 48000.0,
        "skills": [
            "Real-time Data",
            "Statistical Arbitrage",
            "C++"
        ],
        "desc": "Syst\u00e8me d\u00e9tection opportunit\u00e9s arbitrage cross-exchange"
    },
    {
        "title": "High-Frequency Trading System",
        "platform": "Toptal",
        "pay": 45000.0,
        "skills": [
            "C++",
            "Low-latency",
            "Financial Systems"
        ],
        "desc": "Syst\u00e8me de trading haute fr\u00e9quence"
    },
    {
        "title": "Layer 2 Scaling Solution Implementation",
        "platform": "Direct Client",
        "pay": 45000.0,
        "skills": [
            "Rust",
            "ZK-Rollups",
            "Ethereum"
        ],
        "desc": "Impl\u00e9mentation solution Layer 2 pour scaling blockchain"
    },
    {
        "title": "Quantum Cryptography Implementation",
        "platform": "Financial Institution",
        "pay": 45000.0,
        "skills": [
            "Quantum Key Distribution",
            "Cryptography",
            "Python"
        ],
        "desc": "Impl\u00e9mentation cryptographie post-quantique"
    },
    {
        "title": "Spacecraft Telemetry Processing",
        "platform": "NASA Contractor",
        "pay": 45000.0,
        "skills": [
            "Signal Processing",
            "Real-time Systems",
            "C++"
        ],
        "desc": "Traitement donn\u00e9es t\u00e9l\u00e9m\u00e9trie engin spatial"
    },
    {
        "title": "Market Making Bot Development",
        "platform": "Prop Trading",
        "pay": 42000.0,
        "skills": [
            "Python",
            "WebSocket",
            "Risk Management"
        ],
        "desc": "Cr\u00e9ation bot market making automatis\u00e9"
    },
    {
        "title": "Computer Vision - Medical Imaging",
        "platform": "HealthTech Startup",
        "pay": 40000.0,
        "skills": [
            "TensorFlow",
            "Medical Imaging",
            "CNN"
        ],
        "desc": "D\u00e9veloppement IA d\u00e9tection anomalies radiologiques"
    },
    {
        "title": "Satellite Image Analysis AI",
        "platform": "Space Company",
        "pay": 40000.0,
        "skills": [
            "Computer Vision",
            "Remote Sensing",
            "Python"
        ],
        "desc": "IA analyse images satellitaires surveillance terrestre"
    },
    {
        "title": "Quantum Machine Learning Research",
        "platform": "Research Lab",
        "pay": 38000.0,
        "skills": [
            "QML",
            "TensorFlow Quantum",
            "Research"
        ],
        "desc": "Recherche applications ML quantique"
    },
    {
        "title": "AR/VR Training Simulation",
        "platform": "Enterprise",
        "pay": 38000.0,
        "skills": [
            "Unity",
            "Unreal Engine",
            "3D Modeling"
        ],
        "desc": "Simulation formation r\u00e9alit\u00e9 virtuelle entreprise"
    },
    {
        "title": "Edge AI Deployment for Manufacturing",
        "platform": "Industrial",
        "pay": 36000.0,
        "skills": [
            "Edge Computing",
            "TensorFlow Lite",
            "Embedded"
        ],
        "desc": "D\u00e9ploiement IA edge usines manufacturing"
    },
    {
        "title": "Quantum Algorithm Development",
        "platform": "Direct Client",
        "pay": 35000.0,
        "skills": [
            "Qiskit",
            "Quantum Computing",
            "Linear Algebra"
        ],
        "desc": "D\u00e9veloppement algorithme quantique"
    },
    {
        "title": "Cross-Chain Bridge Security Audit",
        "platform": "CertiK",
        "pay": 35000.0,
        "skills": [
            "Solidity",
            "Bridge Security",
            "Multi-chain"
        ],
        "desc": "Audit s\u00e9curit\u00e9 pont inter-cha\u00eenes critique"
    },
    {
        "title": "Fraud Detection Real-time System",
        "platform": "Fintech",
        "pay": 35000.0,
        "skills": [
            "Anomaly Detection",
            "Streaming",
            "Machine Learning"
        ],
        "desc": "Syst\u00e8me d\u00e9tection fraude temps r\u00e9el transactions"
    },
    {
        "title": "Corporate Data Breach Investigation",
        "platform": "Law Firm",
        "pay": 35000.0,
        "skills": [
            "Digital Forensics",
            "Data Recovery",
            "Legal"
        ],
        "desc": "Enqu\u00eate forensic suite violation donn\u00e9es enterprise"
    },
    {
        "title": "Blockchain Supply Chain Tracking",
        "platform": "Logistics",
        "pay": 33000.0,
        "skills": [
            "Hyperledger",
            "IoT",
            "Supply Chain"
        ],
        "desc": "Syst\u00e8me tra\u00e7abilit\u00e9 supply chain blockchain"
    },
    {
        "title": "LLM Fine-tuning for Legal Domain",
        "platform": "Toptal",
        "pay": 32000.0,
        "skills": [
            "PyTorch",
            "Transformers",
            "NLP"
        ],
        "desc": "Fine-tuning mod\u00e8le langage sp\u00e9cialis\u00e9 droit"
    },
    {
        "title": "Renewable Energy Forecasting Model",
        "platform": "Energy Company",
        "pay": 32000.0,
        "skills": [
            "Time Series",
            "Weather Data",
            "Machine Learning"
        ],
        "desc": "Mod\u00e8le pr\u00e9vision production \u00e9nergie renouvelable"
    },
    {
        "title": "Critical Bug Bounty - Banking App",
        "platform": "HackerOne",
        "pay": 30000.0,
        "skills": [
            "Penetration Testing",
            "Mobile Security",
            "API"
        ],
        "desc": "D\u00e9couverte vuln\u00e9rabilit\u00e9 critique application bancaire"
    },
    {
        "title": "Predictive Maintenance ML Model",
        "platform": "Manufacturing",
        "pay": 30000.0,
        "skills": [
            "Time Series",
            "Python",
            "Industrial IoT"
        ],
        "desc": "Mod\u00e8le pr\u00e9diction maintenance \u00e9quipements industriels"
    },
    {
        "title": "E-Discovery Platform Development",
        "platform": "Legal Tech",
        "pay": 30000.0,
        "skills": [
            "Data Processing",
            "Search",
            "Compliance"
        ],
        "desc": "D\u00e9veloppement plateforme e-discovery litigation"
    },
    {
        "title": "DAO Governance System Development",
        "platform": "CryptoJobs",
        "pay": 28000.0,
        "skills": [
            "Solidity",
            "Governance",
            "Tokenomics"
        ],
        "desc": "Cr\u00e9ation syst\u00e8me de gouvernance DAO complet"
    },
    {
        "title": "Recommendation System Optimization",
        "platform": "E-commerce Giant",
        "pay": 28000.0,
        "skills": [
            "Python",
            "Collaborative Filtering",
            "Deep Learning"
        ],
        "desc": "Optimisation syst\u00e8me recommandation produits"
    },
    {
        "title": "Carbon Credit Verification Platform",
        "platform": "Climate Startup",
        "pay": 28000.0,
        "skills": [
            "Blockchain",
            "Environmental Data",
            "Verification"
        ],
        "desc": "Plateforme v\u00e9rification cr\u00e9dits carbone transparente"
    },
    {
        "title": "Voice AI Assistant Development",
        "platform": "Tech Startup",
        "pay": 27000.0,
        "skills": [
            "Speech Recognition",
            "NLP",
            "Python"
        ],
        "desc": "D\u00e9veloppement assistant vocal IA personnalis\u00e9"
    },
    {
        "title": "Customer Churn Prediction System",
        "platform": "Telecom",
        "pay": 26000.0,
        "skills": [
            "Classification",
            "Feature Engineering",
            "SQL"
        ],
        "desc": "Syst\u00e8me pr\u00e9diction attrition clients telecom"
    },
    {
        "title": "Bug Bounty - Critical Vulnerability",
        "platform": "HackerOne",
        "pay": 25000.0,
        "skills": [
            "Penetration Testing",
            "Web Security"
        ],
        "desc": "Test s\u00e9curit\u00e9 application bancaire"
    },
    {
        "title": "IoT Device Security Research",
        "platform": "Direct Client",
        "pay": 25000.0,
        "skills": [
            "Embedded Security",
            "Firmware",
            "Reverse Engineering"
        ],
        "desc": "Recherche vuln\u00e9rabilit\u00e9s dispositifs IoT industriels"
    },
    {
        "title": "AI Workflow Automation System",
        "platform": "Enterprise",
        "pay": 25000.0,
        "skills": [
            "LangChain",
            "APIs",
            "Automation"
        ],
        "desc": "Automatisation workflows enterprise avec IA"
    },
    {
        "title": "Robotic Process Automation",
        "platform": "Banking",
        "pay": 24000.0,
        "skills": [
            "RPA",
            "Python",
            "Process Automation"
        ],
        "desc": "Automatisation processus bancaires r\u00e9p\u00e9titifs"
    },
    {
        "title": "NFT Marketplace Smart Contract Dev",
        "platform": "Toptal",
        "pay": 22000.0,
        "skills": [
            "Solidity",
            "React",
            "Web3.js"
        ],
        "desc": "D\u00e9veloppement smart contracts pour marketplace NFT premium"
    },
    {
        "title": "AI-Powered Document Analysis Tool",
        "platform": "Legal Tech",
        "pay": 22000.0,
        "skills": [
            "OCR",
            "NLP",
            "Document AI"
        ],
        "desc": "Outil analyse automatique documents juridiques"
    },
    {
        "title": "Enterprise Network Penetration Test",
        "platform": "Bugcrowd",
        "pay": 20000.0,
        "skills": [
            "Network Security",
            "Active Directory",
            "Cloud"
        ],
        "desc": "Test intrusion r\u00e9seau entreprise Fortune 500"
    },
    {
        "title": "Custom GPT for Customer Support",
        "platform": "SaaS Company",
        "pay": 20000.0,
        "skills": [
            "OpenAI API",
            "GPT Customization",
            "Integration"
        ],
        "desc": "D\u00e9veloppement GPT personnalis\u00e9 support client"
    },
    {
        "title": "Smart Contract Audit - DeFi Lending Protocol",
        "platform": "Upwork",
        "pay": 18000.0,
        "skills": [
            "Solidity",
            "Security",
            "DeFi"
        ],
        "desc": "Audit s\u00e9curit\u00e9 complet pour protocole de pr\u00eat d\u00e9centralis\u00e9"
    },
    {
        "title": "Cloud Infrastructure Security Audit",
        "platform": "Upwork",
        "pay": 18000.0,
        "skills": [
            "AWS",
            "Azure",
            "Security Compliance"
        ],
        "desc": "Audit s\u00e9curit\u00e9 infrastructure cloud multi-cloud"
    },
    {
        "title": "Smart Contract Audit - DeFi Protocol",
        "platform": "Upwork",
        "pay": 15000.0,
        "skills": [
            "Solidity",
            "Security",
            "Blockchain"
        ],
        "desc": "Audit complet smart contracts"
    },
    {
        "title": "Web Application Security Assessment",
        "platform": "Synack",
        "pay": 15000.0,
        "skills": [
            "OWASP",
            "Web Security",
            "Burp Suite"
        ],
        "desc": "\u00c9valuation compl\u00e8te s\u00e9curit\u00e9 application web"
    },
    {
        "title": "AI Chatbot Enterprise Integration",
        "platform": "Upwork",
        "pay": 15000.0,
        "skills": [
            "OpenAI API",
            "Python",
            "Integration"
        ],
        "desc": "Int\u00e9gration chatbot IA plateforme enterprise"
    },
    {
        "title": "AI Model Optimization - Computer Vision",
        "platform": "Toptal",
        "pay": 12000.0,
        "skills": [
            "Python",
            "TensorFlow",
            "MLOps"
        ],
        "desc": "Fine-tuning mod\u00e8le IA"
    }
];