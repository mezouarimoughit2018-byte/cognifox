import os
from bs4 import BeautifulSoup
import re

file_path = os.path.join("fr", "service-voice-ai.html")

with open(file_path, "r", encoding="utf-8") as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, "html.parser")

# Update html lang
if soup.html:
    soup.html["lang"] = "fr-MA"

# Update hreflang tags
for link in soup.find_all("link", rel="alternate", hreflang="en"):
    link["hreflang"] = "fr"
    if "https://cognifoxai.com/" in link.get("href", ""):
        link["href"] = "https://cognifoxai.com/fr/"

# Add hreflang for English pointing to the root if not present
if not soup.find("link", rel="alternate", hreflang="en"):
    new_link = soup.new_tag("link", rel="alternate", hreflang="en", href="https://cognifoxai.com/")
    soup.head.append(new_link)

# Fix relative paths (CSS, Images, JS)
for tag in soup.find_all(["link", "img", "script", "source"]):
    if tag.name == "link" and tag.get("href"):
        href = tag["href"]
        if not href.startswith("http") and not href.startswith("/") and not href.startswith("../"):
            tag["href"] = "../" + href
    elif tag.name == "img" and tag.get("src"):
        src = tag["src"]
        if not src.startswith("http") and not src.startswith("/") and not src.startswith("data:") and not src.startswith("../"):
            tag["src"] = "../" + src
    elif tag.name == "script" and tag.get("src"):
        src = tag["src"]
        if not src.startswith("http") and not src.startswith("/") and not src.startswith("../"):
            tag["src"] = "../" + src
    elif tag.name == "source" and tag.get("src"):
        src = tag["src"]
        if not src.startswith("http") and not src.startswith("/") and not src.startswith("../"):
            tag["src"] = "../" + src


translations = {
    # Nav
    "Home Page": "Accueil",
    "home page": "accueil",
    "Services": "Services",
    "Voice AI Agents": "Agents IA Vocaux",
    "Chat Bots": "Chatbots",
    "Workflow Automation": "Automatisation des Processus",
    "Web Development": "Développement Web",
    "About Us": "À Propos",
    "Insights": "Actualités",
    "FAQ": "FAQ",
    "Contact Us": "Contactez-nous",
    "contact us": "Contactez-nous",

    # Hero
    "Artificial voice. Natural conversation.": "Voix artificielle. Conversation naturelle.",
    "Deploy hyper-realistic AI voice agents that qualify leads, schedule appointments, and handle support 24/7. Infinite scale, zero latency.": "Déployez des agents vocaux IA hyper-réalistes qui qualifient les prospects, planifient des rendez-vous et gèrent le support 24/7. Évolutivité infinie, zéro latence.",
    "Talk our assistant ": "Parlez à notre assistant ",
    "Call Alex": "Appelez Alex",

    # Sectors
    "Built to Scale Across Every Sector": "Conçu pour Évoluer dans Tous les Secteurs",
    "From healthcare compliance to automotive sales, our AI agents are pre-trained on industry-specific knowledge and workflows. Deploy faster with templates designed for your business needs.": "De la conformité des soins de santé aux ventes automobiles, nos agents IA sont pré-entraînés sur les connaissances et les flux de travail spécifiques à l'industrie. Déployez plus rapidement avec des modèles conçus pour les besoins de votre entreprise.",

    "E-Commerce & Retail": "E-Commerce & Retail",
    "Recover abandoned carts and personalize the shopping experience 24/7. Turn casual browsers into loyal repeat customers on autopilot without increasing support staff.": "Récupérez les paniers abandonnés et personnalisez l'expérience d'achat 24/7. Transformez les navigateurs occasionnels en clients fidèles en pilote automatique sans augmenter le personnel d'assistance.",

    "Legal & Professional Services": "Services Juridiques & Professionnels",
    "Automate client intake, document retrieval, and appointment scheduling. Let your partners focus on billable hours while AI handles the administrative heavy lifting.": "Automatisez l'accueil des clients, la recherche de documents et la prise de rendez-vous. Laissez vos partenaires se concentrer sur les heures facturables pendant que l'IA gère les lourdes tâches administratives.",

    "Hotels": "Hôtels",
    "Provide a 5-star digital concierge experience at scale. Handle bookings, room service requests, and guest amenities instantly, in any language your guests speak.": "Offrez une expérience de conciergerie numérique 5 étoiles à grande échelle. Gérez instantanément les réservations, les demandes de service en chambre et les équipements des clients, dans n'importe quelle langue.",

    "Recruitment & HR": "Recrutement & RH",
    "Screen thousands of resumes in seconds and schedule interviews automatically. Our agents answer candidate FAQs 24/7, ensuring you never miss top talent due to delays.": "Triez des milliers de CV en quelques secondes et planifiez des entretiens automatiquement. Nos agents répondent aux FAQ des candidats 24/7, garantissant que vous ne manquiez jamais les meilleurs talents.",

    "Healthcare": "Santé",
    "HIPAA-compliant patient engagement. Automate appointment scheduling, prescription refills, and triage to free up staff for patient care.": "Engagement des patients conforme à la HIPAA. Automatisez la prise de rendez-vous, le renouvellement des ordonnances et le triage pour libérer le personnel pour les soins aux patients.",

    "Logistics & Supply Chain": "Logistique & Chaîne d'Approvisionnement",
    "Track shipments and coordinate drivers instantly. Our AI handles status updates and dispatch routing 24/7 to keep your supply chain moving.": "Assurez le suivi des expéditions et coordonnez les chauffeurs instantanément. Notre IA gère les mises à jour de statut 24/7 pour maintenir votre chaîne d'approvisionnement en mouvement.",

    # Integrations
    "Integrate with your workspace": "Intégrez-vous à votre espace de travail",
    "Connect your AI agent with the tools you already use. Seamlessly sync data, trigger workflows, and automate tasks across your entire stack.": "Connectez votre agent IA aux outils que vous utilisez déjà. Synchronisez les données de manière transparente, déclenchez des flux de travail et automatisez les tâches sur l'ensemble de votre infrastructure.",

    # Agent preview
    "Design, test and deploy AI powered voice agents that are fast, human-like, and scalable.": "Concevez, testez et déployez des agents vocaux propulsés par l'IA qui sont rapides, humains et évolutifs.",

    "Smart Scheduling Agents": "Agents de Planification Intelligents",
    "Automate lead management with AI agents that qualify prospects and synchronize confirmed appointments directly with your calendar.": "Automatisez la gestion des leads avec des agents IA qui qualifient les prospects et synchronisent les rendez-vous confirmés directement avec votre calendrier.",

    "Multi-language Support": "Support Multilingue",
    "Expand your global reach with AI agents capable of professional communication in 20+ languages, providing native-level fluency for international users.": "Élargissez votre portée mondiale avec des agents IA capables de communiquer de manière professionnelle dans plus de 20 langues, offrant une fluidité de niveau natif pour les utilisateurs internationaux.",

    "Hi! I'd like to schedule a demo for next Thursday.": "Bonjour ! J'aimerais planifier une démonstration pour jeudi prochain.",
    "Of course! I have 10:00 AM or 2:00 PM available. Which works best?": "Bien sûr ! Je suis disponible à 10h00 ou à 14h00. Qu'est-ce qui vous convient le mieux ?",
    "2:00 PM sounds perfect.": "14h00, c'est parfait.",

    # OS Section
    "Cognifox Agent OS": "Cognifox Agent OS",

    # Bento Grid
    "Why Visionary Brands Choose": "Pourquoi les Marques Visionnaires Choisissent",
    "Cognifox": "Cognifox",
    "We don't just build softwaren, we engineer digital ecosystems. From high-converting websites to invisible automation, we turn your manual operations into a scalable growth engine.": "Nous ne concevons pas simplement des logiciels, nous créons des écosystèmes numériques. Des sites web à fort taux de conversion aux automatisations invisibles, nous transformons vos opérations manuelles en moteur de croissance évolutif.",

    "From Chaos to Clarity in Weeks": "Du Chaos à la Clarté en Quelques Semaines",
    "We deploy custom digital infrastructures websites, automations, and CRMs that start generating measurable ROI immediately.": "Nous déployons des infrastructures numériques personnalisées, des sites web, des automatisations et des CRM qui génèrent un ROI mesurable immédiatement.",
    "Monthly revenue": "Revenu mensuel",

    "Uncompromised Privacy": "Confidentialité Sans Compromis",
    "Your data belongs to you. We implement strict access controls and secure data handling protocols, guaranteeing that your sensitive business intelligence is never exposed or shared.": "Vos données vous appartiennent. Nous mettons en œuvre des contrôles d'accès stricts et des protocoles sécurisés de traitement des données, garantissant que vos informations sensibles ne sont jamais exposées ou partagées.",

    "Unmatched Operational Efficiency": "Efficacité Opérationnelle Inégalée",
    "Our smart workflows run 24/7, eliminating human error and friction. We build systems that handle the heavy lifting so your team can focus on closing deals.": "Nos workflows intelligents fonctionnent 24/7, éliminant l'erreur humaine et les frictions. Nous construisons des systèmes qui prennent en charge les tâches lourdes pour que votre équipe puisse se concentrer sur les ventes.",

    "Efficiency Boost": "Boost d'Efficacité",
    "System Uptime": "Disponibilité du Système",
    "Conversion Rate": "Taux de Conversion",

    "Total Control & Visibility": "Visibilité et Contrôle Totaux",
    "Our custom dashboards give you real-time analytics and direct control over every automated process and agent.": "Nos tableaux de bord personnalisés vous offrent des analyses en temps réel et un contrôle direct sur chaque processus automatisé et agent.",
    "Real-Time Analytics": "Analyses en Temps Réel",
    "Lead Scoring": "Notation des Leads",

    "Don't Just Compete": "Ne Vous Contentez Pas de Concourir",
    "Dominate with Digital": "Dominez avec la Précision",
    "Precision.": "Numérique.",

    "Common Questions": "Questions Fréquentes",
    "Everything you need to know about our Voice AI solutions.": "Tout ce que vous devez savoir sur nos solutions Vocales IA.",

    "How quickly can you deploy?": "À quelle vitesse pouvez-vous déployer ?",
    "We can typically deploy a fully functional pilot agent within 48-72 hours. For enterprise-scale deployments with complex integrations, our typical timeline is 2-4 weeks.": "Nous pouvons généralement déployer un agent pilote 100% fonctionnel sous 48 à 72 heures. Pour des déploiements à grande échelle avec des intégrations complexes, notre délai typique est de 2 à 4 semaines.",

    "What integrations do you support?": "Quelles intégrations prenez-vous en charge ?",
    "Our agents seamlessly connect with your existing stack, including CRM systems (HubSpot, Salesforce), support tools (Zendesk, Intercom), and custom APIs via REST/GraphQL.": "Nos agents se connectent parfaitement à votre pile existante, notamment les systèmes CRM (HubSpot, Salesforce), les outils de support (Zendesk, Intercom) et les API personnalisées via REST/GraphQL.",

    "Is my data secure?": "Mes données sont-elles sécurisées ?",
    "Absolutely. We are SOC2 Type II compliant and encrypt all data at rest and in transit. We prioritize privacy and never use your data to train public models without explicit consent.": "Absolument. Nous sommes conformes à la norme SOC2 Type II et chiffrons toutes les données au repos et en transit. Nous privilégions la confidentialité et n'utilisons jamais vos données pour entraîner des modèles publics sans consentement explicite.",

    "Can I customize the voice?": "Puis-je personnaliser la voix ?",
    "Yes! You can choose from our library of premium ultra-realistic voices or clone your own custom brand voice. We also support multi-language capabilities with native accents.": "Oui ! Vous pouvez choisir parmi notre bibliothèque de voix ultra-réalistes de qualité supérieure ou cloner la voix personnalisée de votre propre marque. Nous offrons également des capacités multilingues complètes.",

    "What if I need specialized logic?": "Et si j'ai besoin d'une logique spécialisée ?",
    "Our \"Forward-Deployed Engineers\" work directly with your team to build custom function calling and logic branches, ensuring the AI handles complex business rules perfectly.": "Nos ingénieurs travaillent directement avec votre équipe pour créer des appels de fonctions personnalisés et des branches logiques, en veillant à ce que l'IA gère parfaitement les règles métier complexes.",
}

# Generic text replacment
for tag in soup.find_all(['h1', 'h2', 'h3', 'h4', 'span', 'p', 'a', 'div', 'button', 'summary']):
    if tag.string:
        clean_text = tag.string.strip()
        if clean_text in translations:
            tag.string.replace_with(translations[clean_text])

# Handle specific replacements that involve inner elements 
html_str = str(soup)

html_replacements = [
    ('<title>Voice AI Agents | Cognifox</title>', '<title>Agents Vocaux IA | Cognifox</title>'),
    ('content="Cognifox provides custom AI voice agents that sound human, handle inbound/outbound calls 24/7, and integrate with your CRM. Future-proof your operations today."', 'content="Cognifox fournit des agents vocaux IA sur mesure qui semblent humains, gèrent les appels entrants/sortants 24/7 et s\'intègrent à votre CRM."'),
    ('<h2>Why Visionary Brands Choose <br/> Cognifox</h2>', '<h2>Pourquoi les Marques Visionnaires Choisissent <br/> Cognifox</h2>'),
    ('<h2 class="bento-cta-text">Don\'t Just Compete<br/>Dominate with Digital<br/>Precision.</h2>', '<h2 class="bento-cta-text">Ne Vous Contentez Pas de Concourir<br/>Dominez avec la Précision<br/>Numériqe.</h2>'),
    ('<p class="aos-subtitle">All your leads. One single command center. <span style="color: #e2e2e2; font-weight: 500;">Automatically capture</span>, qualify, and organize every interaction from every channel synced instantly to your pocket</p>', '<p class="aos-subtitle">Tous vos prospects. Un seul centre de commande. <span style="color: #e2e2e2; font-weight: 500;">Capturez automatiquement</span>, qualifiez et organisez chaque interaction depuis chaque canal synchronisé instantanément dans votre poche.</p>')
]

for old, new in html_replacements:
    html_str = html_str.replace(old, new)


with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_str)

print("Updated service-voice-ai.html")
