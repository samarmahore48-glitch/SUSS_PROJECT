import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_utility.settings')
django.setup()

from core.models import JobMarket

job_data = [
    # WEB DEVELOPMENT
    ("Full Stack Developer", "Python, Django, React, PostgreSQL, JavaScript, HTML, CSS", "Build complete web apps."),
    ("Frontend Engineer", "React, Tailwind, TypeScript, Figma, HTML, CSS, JavaScript", "Design high-end UIs."),
    ("Backend Developer", "Node.js, Express, MongoDB, Redis, Docker, AWS", "Handle server-side logic."),
    ("Django Specialist", "Python, Django, Celery, Redis, PostgreSQL, REST API", "Expert in Django ecosystems."),
    ("UI/UX Developer", "CSS, HTML, Figma, Adobe XD, JavaScript, Sass", "Focus on user experience."),
    
    # DATA SCIENCE & AI
    ("Data Scientist", "Python, Pandas, NumPy, Scikit-Learn, SQL, Statistics", "Analyze complex data sets."),
    ("Machine Learning Engineer", "Python, TensorFlow, PyTorch, Keras, OpenCV, Math", "Build and deploy AI models."),
    ("AI Researcher", "Python, Research, Deep Learning, NLP, Computer Vision", "Advance the field of AI."),
    ("Data Analyst", "SQL, Excel, PowerBI, Tableau, Python, Statistics", "Visualize business insights."),
    ("NLP Engineer", "Python, NLTK, Spacy, Transformers, BERT, LLMs", "Work with language models."),

    # CLOUD & DEVOPS
    ("Cloud Architect", "AWS, Azure, GCP, TerraForm, Kubernetes, Networking", "Design cloud infrastructure."),
    ("DevOps Engineer", "Docker, Kubernetes, Jenkins, Git, Linux, Ansible", "Automate deployment pipelines."),
    ("Site Reliability Engineer", "Python, Go, Linux, Monitoring, Incident Response", "Maintain system uptime."),
    ("Cyber Security Analyst", "Networking, Linux, Penetration Testing, Wireshark, SIEM", "Secure company assets."),
    ("Security Engineer", "Cryptography, Firewalls, Python, Ethical Hacking", "Build secure systems."),

    # MOBILE & SOFTWARE
    ("Android Developer", "Kotlin, Java, Android SDK, Firebase, Retrofit", "Build mobile apps for Android."),
    ("iOS Developer", "Swift, SwiftUI, Objective-C, Xcode, CoreData", "Build mobile apps for Apple."),
    ("Flutter Developer", "Dart, Flutter, Firebase, State Management, API", "Cross-platform mobile apps."),
    ("Game Developer", "C++, C#, Unity, Unreal Engine, Shaders", "Build immersive 3D games."),
    ("Embedded Systems Engineer", "C, C++, RTOS, Microcontrollers, Arduino", "Work with hardware and IoT."),

    # ADDITIONAL ROLES (to reach 50)
    ("Blockchain Developer", "Solidity, Ethereum, Web3.js, Rust, Cryptography", "Build decentralized apps."),
    ("QA Automation Engineer", "Selenium, Python, PyTest, JIRA, Regression Testing", "Test software automatically."),
    ("Product Manager", "Agile, Scrum, Product Roadmap, Market Analysis", "Lead product development."),
    ("Database Administrator", "SQL, Oracle, Performance Tuning, Backup, Security", "Manage large databases."),
    ("Software Architect", "System Design, Microservices, Scalability, Java", "Design system blueprints."),
    ("Python Developer", "Python, Flask, API, Scripting, Automation", "General Python programming."),
    ("Java Developer", "Java, Spring Boot, Hibernate, Maven, MySQL", "Enterprise software development."),
    ("C++ Engineer", "C++, STL, Multi-threading, Algorithms, Data Structures", "High-performance systems."),
    ("React Developer", "React, Redux, Hooks, JavaScript, CSS", "Modern web interfaces."),
    ("Angular Developer", "Angular, TypeScript, RxJS, HTML, CSS", "Enterprise-scale frontends."),
    ("Vue Developer", "Vue.js, Vuex, JavaScript, HTML, CSS", "Lightweight web apps."),
    ("PHP Developer", "PHP, Laravel, MySQL, JavaScript, HTML", "Work with PHP frameworks."),
    ("Ruby on Rails Dev", "Ruby, Rails, PostgreSQL, JavaScript, Redis", "Rapid web development."),
    ("GO Developer", "Go, Microservices, Concurrency, Docker, Kubernetes", "High-performance backend."),
    ("Rust Engineer", "Rust, Memory Safety, WebAssembly, Networking", "Build safe/fast systems."),
    ("Swift Developer", "Swift, MacOS, iOS, SwiftUI", "Apple ecosystem development."),
    ("PHP/WordPress Dev", "PHP, WordPress, SEO, JavaScript, MySQL", "CMS management."),
    ("Salesforce Developer", "Apex, Lightning, SOQL, CRM, Salesforce", "Cloud CRM development."),
    ("AR/VR Engineer", "Unity, C#, 3D Modeling, Oculus SDK", "Augmented reality builds."),
    ("IoT Engineer", "MQTT, Python, Raspberry Pi, Sensors, AWS IoT", "Internet of Things."),
    ("Big Data Engineer", "Hadoop, Spark, Kafka, Scala, Hive", "Handle petabytes of data."),
    ("Pentester", "Kali Linux, Metasploit, Nmap, Web Security", "Ethical hacking."),
    ("Cloud Security", "AWS Security, IAM, Encryption, Compliance", "Secure the cloud."),
    ("System Admin", "Linux, Windows Server, AD, Shell Scripting", "IT infrastructure maintenance."),
    ("Network Engineer", "Cisco, Routing, Switching, TCP/IP, VPN", "Manage connectivity."),
    ("Automation Specialist", "RPA, UiPath, Python, Zapier, Selenium", "Automate business workflows."),
    ("Technical Writer", "Documentation, API Guides, Markdown, Git", "Write technical manuals."),
    ("Solutions Architect", "Cloud, Pre-sales, Architecture, Costing", "Bridge tech and business."),
    ("Lead Developer", "Mentorship, Code Review, Strategy, Architecture", "Lead a team of coders."),
    ("Junior Dev", "HTML, CSS, JavaScript, Basic Python", "Entry level coding role.")
]

for title, skills, desc in job_data:
    JobMarket.objects.get_or_create(
        title=title,
        required_skills=skills,
        description=desc
    )

print(f"Successfully added {len(job_data)} professional roles!")