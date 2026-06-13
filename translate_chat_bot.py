import os
from bs4 import BeautifulSoup
import re

file_path = os.path.join("fr", "chat-bot.html")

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

# Update internal links to .html files to point to current directory (in fr/) if they exist
# Wait, for internal links in navigation, they are handled generally by setting them:
# Home -> index.html (already in fr folder)
# About -> About Us.html
# Note: Since we are in fr/ folder, the relative links to .html are still correct assuming we have these HTML files in fr/ eventually.

# Translations dictionary
translations = {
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
    "Build intelligent chat agents with Cognifox ›": "Créez des agents conversationnels intelligents avec Cognifox ›",
    "New": "Nouveau",
    "A chatbot system that": "Un système de chatbot qui",
    "works like an Organiser": "fonctionne comme un Organisateur",
    "Great conversations deserve a system that does it all, from qualifying leads and smooth appointments to helping you scale and track performance.": "Les excellentes conversations méritent un système complet, de la qualification des prospects aux rendez-vous fluides, pour vous aider à évoluer et suivre les performances.",
    "Deploy Agent": "Déployer un Agent",
    "Cost Reduction": "Réduction des Coûts",
    "Availability": "Disponibilité",
    "Resolution Speed": "Vitesse de Résolution",
    "Conversions": "Conversions",
    "The Challenge": "Le Défi",
    "Traditional Sales are": "Les Ventes Traditionnelles Vous",
    "Losing You Money.": "Font Perdre de l'Argent.",
    "Scaling a business is hard when your storefront relies on manual effort. Experience the friction that's holding your growth back.": "Faire évoluer une entreprise est difficile lorsque votre vitrine repose sur des efforts manuels. Découvrez les frictions qui freinent votre croissance.",
    "Leads Slipping Away": "Des Prospects qui s'Échappent",
    "60% of leads drop off if not contacted within 5 minutes. Most teams take hours, if not days, to respond.": "60% des prospects abandonnent s'ils ne sont pas contactés dans les 5 minutes. La plupart des équipes mettent des heures, voire des jours, à répondre.",
    "Expensive Scaling": "Une Évolution Coûteuse",
    "Hiring 24/7 staff for international support is costly and complex. Human capacity eventually hits a ceiling.": "Embaucher du personnel 24/7 pour un support international est coûteux et complexe. La capacité humaine finit par atteindre un plafond.",
    "Unqualified Traffic": "Trafic Non Qualifié",
    "Your team wastes valuable time on tire-kickers instead of high-intent buyers who are ready to purchase now.": "Votre équipe perd un temps précieux avec les curieux au lieu des acheteurs intentionnistes prêts à acheter maintenant.",
    "Sell More.": "Vendez Plus.",
    "With Better Chat.": "Avec de Meilleurs Chats.",
    "We build intelligent AI chatbots that engage your customers and help boost conversions and sales 24/7.": "Nous concevons des chatbots IA intelligents qui engagent vos clients et aident à augmenter les conversions et les ventes 24/7.",
    "Start Boosting Sales": "Commencez à Booster vos Ventes",
    # Chat specific content:
    "I am looking for the best": "Je cherche la meilleure",
    "sunscreen": "crème solaire",
    "to buy for my": "à acheter pour ma",
    "sensitive skin.": "peau sensible.",
    "Sure! These items are top-rated for sensitive skin and offer high UV protection:": "Bien sûr ! Ces produits sont les mieux notés pour les peaux sensibles et offrent une haute protection UV :",
    "Add to cart": "Ajouter au panier",
    
    "Lead Management": "Gestion des Prospects",
    "Hot Leads (12)": "Prospects Chauds (12)",
    "High Intent": "Haute Intention",
    "Warm Lead": "Prospect Tiède",
    "Ready to Buy": "Prêt à Acheter",
    
    "Effortlessly segment leads for your sales team": "Segmentez sans effort les leads pour votre équipe commerciale",
    "Organize and categorize potential customers automatically using our AI agent, helping your sales team focus on high intent leads and the most promising prospects.": "Organisez et catégorisez automatiquement les clients potentiels à l'aide de notre agent IA, aidant votre équipe commerciale à se concentrer sur les leads à forte intention et les prospects les plus prometteurs.",
    
    "Deploy your agent anywhere your customers are": "Déployez votre agent là où se trouvent vos clients",
    "Automate conversations across WhatsApp, Instagram, Messenger, and Slack with a single unified agent that keeps your brand consistent.": "Automatisez les conversations sur WhatsApp, Instagram, Messenger et Slack avec un seul agent unifié qui maintient la cohérence de votre marque.",
    
    "Next-Gen Automation": "Automatisation Nouvelle Génération",
    "More than just a chatbot.": "Plus qu'un simple chatbot.",
    "Your AI agent connects to your entire tech stack, automating complex workflows that traditionally required manual effort.": "Votre agent IA se connecte à l’ensemble de vos outils technologiques, automatisant des flux de travail complexes qui nécessitaient auparavant un effort manuel.",
    
    "Instant Support": "Support Instantané",
    "Capture Lead": "Capturer le Prospect",
    "Boost Customer Satisfaction": "Booster la Satisfaction Client",
    "24/7 Support": "Support 24/7",
    
    "Internal Agents for": "Agents Internes pour des",
    "Modern Team Workflows.": "Workflows d'Équipe Modernes.",
    "We build intelligent AI assistance for your internal team operations, helping you automate knowledge management and coordination.": "Nous concevons une assistance IA intelligente pour vos opérations internes, vous aidant à automatiser la gestion des connaissances et la coordination.",
    
    "Demo our dashboard.": "Découvrez notre tableau de bord.",
    "Internal Knowledge": "Connaissances Internes",
    "Transform your company manuals, SOPs, and wikis into an instant internal helpdesk that answers team questions in seconds.": "Transformez vos manuels d'entreprise, SOPs et wikis en un centre d'assistance interne instantané qui répond aux questions de l'équipe en quelques secondes.",
    "Ops Automation": "Automatisation des Opérations",
    "Bridge your internal tools. Let your team check inventory, update CRM records, and trigger workflows directly through chat.": "Reliez vos outils internes. Permettez à votre équipe de vérifier les stocks, mettre à jour le CRM et déclencher des workflows directement via le chat.",
    "Team Coordination": "Coordination d'Équipe",
    "Streamline internal logistics from meeting scheduling to task assignment with AI that understands your organization’s structure.": "Optimisez la logistique interne, de la planification des réunions à l'attribution des tâches, avec une IA qui comprend la structure de votre entreprise.",

    "Simple Roadmap": "Feuille de Route Simple",
    "Go live in three simple steps.": "Mise en ligne en trois étapes simples.",
    "Complexity simplified. We've optimized the deployment process so you can focus on results, not technical hurdles.": "La complexité simplifiée. Nous avons optimisé le processus de déploiement pour que vous puissiez vous concentrer sur les résultats, pas sur les obstacles techniques.",
    
    "Architecture Design": "Conception de l'Architecture",
    "We map out a secure, scalable digital infrastructure that aligns perfectly with your long-term business objectives.": "Nous concevons une infrastructure numérique sécurisée et évolutive qui s'aligne parfaitement avec vos objectifs commerciaux à long terme.",
    "Agile Development": "Développement Agile",
    "Our engineers build and test your custom solutions in rapid sprints, ensuring a flawless, bug-free launch.": "Nos ingénieurs développent et testent vos solutions sur mesure lors de sprints rapides, garantissant un lancement sans faille et sans bug.",
    "Ecosystem Optimization": "Optimisation de l'Écosystème",
    "Post-launch, we don't disappear. We monitor system health and refine algorithms to keep your business ahead of the curve.": "Après le lancement, nous restons présents. Nous surveillons la santé du système et affinons les algorithmes pour maintenir votre entreprise à la pointe.",
    
    "Why Visionary Brands Choose": "Pourquoi les Marques Visionnaires Choisissent",
    "Cognifox": "Cognifox",
    "We don't just build software, we engineer digital ecosystems. From high-converting websites to invisible automation, we turn your manual operations into a scalable growth engine.": "Nous ne concevons pas simplement des logiciels, nous créons des écosystèmes numériques. Des sites web à fort taux de conversion aux automatisations invisibles, nous transformons vos opérations manuelles en moteur de croissance évolutif.",
    
    "From Chaos to Clarity in Weeks": "Du Chaos à la Clarté en Quelques Semaines",
    "We deploy custom digital infrastructures websites, automations, and CRMs that start generating measurable ROI immediately.": "Nous déployons des infrastructures numériques personnalisées, des sites web, des automatisations et des CRM qui génèrent un ROI mesurable immédiatement.",
    
    "Uncompromised Privacy": "Une Confidentialité sans Compromis",
    "Your data belongs to you. We implement strict access controls and secure data handling protocols, guaranteeing that your sensitive business intelligence is never exposed or shared.": "Vos données vous appartiennent. Nous mettons en œuvre des contrôles d'accès stricts et des protocoles sécurisés de traitement des données, garantissant que vos informations sensibles ne sont jamais exposées.",
    
    "Unmatched Operational Efficiency": "Efficacité Opérationnelle Inégalée",
    "Our smart workflows run 24/7, eliminating human error and friction. We build systems that handle the heavy lifting so your team can focus on closing deals.": "Nos workflows intelligents fonctionnent 24/7, éliminant l'erreur humaine et les frictions. Nous construisons des systèmes qui prennent en charge les tâches lourdes pour que votre équipe puisse se concentrer sur les ventes.",
    "Efficiency Boost": "Boost d'Efficacité",
    "System Uptime": "Disponibilité du Système",
    "Conversion Rate": "Taux de Conversion",
    
    "Total Control & Visibility": "Visibilité & Contrôle Totaux",
    "Our custom dashboards give you real-time analytics and direct control over every automated process and agent.": "Nos tableaux de bord personnalisés vous offrent des analyses en temps réel et un contrôle direct sur chaque processus automatisé et agent.",
    
    "Real-Time Analytics": "Analyses en Temps Réel",
    "Lead Scoring": "Notation des Prospects",
    
    "Don't Just Compete": "Ne Vous Contentez Pas de Concourir",
    "Dominate with Digital": "Dominez avec la Précision",
    "Precision.": "Numérique.",
    
    "Common Questions": "Questions Fréquentes",
    "Everything you need to know about our Chat AI solutions.": "Tout ce que vous devez savoir sur nos solutions Chat IA.",
    
    "How quickly can you deploy?": "À quelle vitesse pouvez-vous déployer ?",
    "We can typically deploy a fully functional pilot agent within 48-72 hours. For enterprise-scale deployments with complex integrations, our typical timeline is 2-4 weeks.": "Nous pouvons généralement déployer un agent pilote 100% fonctionnel sous 48 à 72 heures. Pour des déploiements à grande échelle avec des intégrations complexes, notre délai typique est de 2 à 4 semaines.",
    
    "What integrations do you support?": "Quelles intégrations prenez-vous en charge ?",
    "Our agents seamlessly connect with your existing stack, including CRM systems (HubSpot, Salesforce), support tools (Zendesk, Intercom), and custom APIs via REST/GraphQL.": "Nos agents se connectent parfaitement à votre pile existante, notamment les systèmes CRM (HubSpot, Salesforce), les outils de support (Zendesk, Intercom) et les API personnalisées via REST/GraphQL.",
    
    "Is my data secure?": "Mes données sont-elles sécurisées ?",
    "Absolutely. We are SOC2 Type II compliant and encrypt all data at rest and in transit. We prioritize privacy and never use your data to train public models without explicit consent.": "Absolument. Nous sommes conformes à la norme SOC2 Type II et chiffrons toutes les données au repos et en transit. Nous privilégions la confidentialité et n'utilisons jamais vos données pour entraîner des modèles publics sans consentement explicite.",
    
    "Can I customize the persona?": "Puis-je personnaliser le persona ?",
    "Yes! You can choose from our library of premium specialized personas or clone your own custom brand tone. We also support multi-language capabilities with native phrasing.": "Oui ! Vous pouvez choisir parmi notre bibliothèque de personas spécialisés premium ou cloner la propre tonalité de votre marque. Nous prenons également en charge les capacités multilingues avec une formulation native.",
    
    "What if I need specialized logic?": "Et si j'ai besoin d'une logique spécialisée ?",
    "Our \"Forward-Deployed Engineers\" work directly with your team to build custom function calling and logic branches, ensuring the AI handles complex business rules perfectly.": "Nos ingénieurs travaillent directement avec votre équipe pour créer des appels de fonctions personnalisés et des branches logiques, en veillant à ce que l'IA gère parfaitement les règles métier complexes."
}

# Translate generic text within elements
for tags in soup.find_all(['h1', 'h2', 'h3', 'h4', 'span', 'p', 'a', 'div', 'button', 'summary']):
    if tags.string:
        clean_text = tags.string.strip()
        if clean_text in translations:
            tags.string.replace_with(translations[clean_text])

# Handle specific replacements that involve inner elements like <br>
html_str = str(soup)

html_replacements = [
    # Metadata
    ('<title>Chat AI Agents | Cognifox</title>', '<title>Agents Chat IA | Cognifox</title>'),
    ('content="Deploy intelligent AI chatbots that qualify leads and support customers 24/7. Advanced multi-agent orchestration for modern businesses.', 'content="Déployez des chatbots IA intelligents qui qualifient les prospects et assistent les clients 24/7. Orchestration multi-agents avancée pour les entreprises modernes.'),
    ('content="Convert more visitors into customers with intelligent 24/7 AI chat agents.', 'content="Convertissez plus de visiteurs en clients avec des agents conversationnels IA intelligents 24/7.'),

    ('<h1>A chatbot system that<br/>works like an Organiser</h1>', '<h1>Un système de chatbot qui<br/>fonctionne comme un Organisateur</h1>'),
    ('<h2>Traditional Sales are<br/>Losing You Money.</h2>', '<h2>Les Ventes Traditionnelles Vous<br/>Font Perdre de l\'Argent.</h2>'),
    ('<h2>Sell More.<br/>With Better Chat.</h2>', '<h2>Vendez Plus.<br/>Avec de Meilleurs Chats.</h2>'),
    ('<h2>Internal Agents for<br/>Modern Team Workflows.</h2>', '<h2>Agents Internes pour des<br/>Workflows d\'Équipe Modernes.</h2>'),
    ('<h2>Why Visionary Brands Choose <br/> Cognifox</h2>', '<h2>Pourquoi les Marques Visionnaires Choisissent <br/> Cognifox</h2>'),
    ('<h2 class="bento-cta-text">Don\'t Just Compete<br/>Dominate with Digital<br/>Precision.</h2>', '<h2 class="bento-cta-text">Ne Vous Contentez Pas de Concourir<br/>Dominez avec la Précision<br/>Numériqe.</h2>'),

    ('I am looking for the best <span class="word-highlight">sunscreen</span> to buy for my', 'Je cherche la meilleure <span class="word-highlight">crème solaire</span> à acheter pour ma'),
    ('<span class="word-highlight">sensitive skin.</span>', '<span class="word-highlight">peau sensible.</span>'),
    ('We don\'t just build softwaren', 'Nous ne concevons pas seulement des logiciels')
]

for old, new in html_replacements:
    html_str = html_str.replace(old, new)


with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_str)

print("Updated chat-bot.html")
