import re

file_path = "c:/Users/pc/OneDrive/Desktop/website redesign/fr/automation.html"
with open(file_path, 'r', encoding='utf-8') as file:
    content = file.read()

replacements = [
    # Metadata & Head
    (r'<html lang="en">', r'<html lang="fr-MA">'),
    (r'content="Automate complex workflows and scale faster with Cognifox AI\. We engineer custom automation solutions that eliminate manual friction\."', r'content="Automatisez les workflows complexes et évoluez plus rapidement avec Cognifox AI. Nous concevons des solutions d\'automatisation sur mesure qui éliminent les frictions manuelles."'),
    (r'<title>Workflow Automation \| Cognifox</title>', r'<title>Automatisation des Workflows | Cognifox</title>'),
    (r'content="Unlock enterprise-grade efficiency with custom AI automation workflows\."', r'content="Débloquez une efficacité de niveau entreprise avec des workflows d\'automatisation IA sur mesure."'),
    
    # Path Fixes for external assets (lazy replace only those without http prefix)
    (r'href="style\.css\?v=6"', r'href="../style.css?v=6"'),
    (r'href="css/mobile-nav\.css"', r'href="../css/mobile-nav.css"'),
    (r'src="images/logo\.png"', r'src="../images/logo.png"'),
    (r'src="images/webhook\.png"', r'src="../images/webhook.png"'),
    (r'src="images/salesforce-logo\.png"', r'src="../images/salesforce-logo.png"'),
    (r'href="images/logoweb\.png"', r'href="../images/logoweb.png"'),
    (r'src="images/vecteezy_dark-abstract-3d-form-resembling-a-crystal-or-fluid_72164714\.mp4"', r'src="../images/vecteezy_dark-abstract-3d-form-resembling-a-crystal-or-fluid_72164714.mp4"'),
    (r'src="images/gmail\.png"', r'src="../images/gmail.png"'),
    (r'src="images/slack\.png"', r'src="../images/slack.png"'),
    (r'src="images/human\.png"', r'src="../images/human.png"'),
    (r'src="images/hubspot-logo\.png"', r'src="../images/hubspot-logo.png"'),
    (r'src="images/zoomdash\.png"', r'src="../images/zoomdash.png"'),
    (r'src="images/cogni-Photoroom\.png"', r'src="../images/cogni-Photoroom.png"'),
    (r'src="images/Google_Drive_logo\.png"', r'src="../images/Google_Drive_logo.png"'),
    (r'src="images/go-high-level\.png"', r'src="../images/go-high-level.png"'),
    (r'src="images/whatsapp-logo\.png"', r'src="../images/whatsapp-logo.png"'),
    (r'src="images/e-commerce\.jpg"', r'src="../images/e-commerce.jpg"'),
    (r'src="images/legal\.jpg"', r'src="../images/legal.jpg"'),
    (r'src="images/hotel\.jpg"', r'src="../images/hotel.jpg"'),
    (r'src="images/hr\.jpg"', r'src="../images/hr.jpg"'),
    (r'src="images/clinic\.jpg"', r'src="../images/clinic.jpg"'),
    (r'src="images/suply chain\.jpg"', r'src="../images/suply chain.jpg"'),
    (r'src="images/dashboard\.png"', r'src="../images/dashboard.png"'),
    (r'src="images/cognifox-os-mobile\.png"', r'src="../images/cognifox-os-mobile.png"'),
    (r'src="images/security\.jpg"', r'src="../images/security.jpg"'),
    (r'src="images/worldmap\.png"', r'src="../images/worldmap.png"'),
    (r'url\(\'images/article\.jpg\'\)', r'url(\'../images/article.jpg\')'),
    (r'url\(\'images/website-creation\.jpg\'\)', r'url(\'../images/website-creation.jpg\')'),
    (r'url\(\'images/transformation-digital\.jpg\'\)', r'url(\'../images/transformation-digital.jpg\')'),

    (r'src="js/main\.js"', r'src="../js/main.js"'),
    (r'src="js/interactive-card\.js"', r'src="../js/interactive-card.js"'),
    (r'src="js/dotted-glow\.js"', r'src="../js/dotted-glow.js"'),
    (r'src="js/world-map\.js"', r'src="../js/world-map.js"'),
    (r'src="js/animated-notifications\.js"', r'src="../js/animated-notifications.js"'),
    (r'src="js/animated-beam\.js"', r'src="../js/animated-beam.js"'),
    (r'src="js/form-handler\.js"', r'src="../js/form-handler.js"'),

    # Navbar is handled separately or we let it be English if it's too complex... Wait, let's fix the navbar links
    (r'href="index\.html">\s*home\s*page\s*</a>', r'href="index.html">Accueil</a>'),
    (r'>Services\s*<svg', r'>Services\n                        <svg'),
    (r'>Voice AI Agents<', r'>Agents Vocaux IA<'),
    (r'>Chat Bots<', r'>Chatbots<'),
    (r'>Workflow Automation<', r'>Automatisation<'),
    (r'>Web Development<', r'>Développement Web<'),
    (r'>About\s*Us<', r'>À Propos<'),
    (r'>Insights<', r'>Actualités<'),
    (r'>Contact Us<', r'>Contactez-nous<'),
    (r'>Home Page<', r'>Accueil<'),

    # Language switcher (I'll insert it manually using replace_file_content if needed, but wait it doesn't exist in web-dev yet!)
    # We can inject it before the Contact Us button.
    (r'(<div class="nav-actions flex items-center">)', r'<!-- Language Switcher -->\n                <div class="flex items-center gap-2 bg-white/5 border border-white/10 rounded-full px-2 py-1 backdrop-blur-sm mr-2">\n                    <a href="../automation.html" class="text-[10px] font-medium tracking-tighter text-white/50 hover:text-white transition-colors px-2 py-1">EN</a>\n                    <a href="automation.html" class="text-[10px] font-bold tracking-tighter text-white bg-white/10 rounded-full px-2 py-1">FR</a>\n                </div>\n                \g<1>'),

    # Hero Section
    (r'Turning Business into <br>[\s\n]*<span>AI-Powered Machine\.</span>', r'Transformez votre Entreprise en <br>\n                    <span>Machine Intelligente (IA).</span>'),
    (r'Automate workflows, optimize operations, and scale faster with AI solutions\.', r'Automatisez les workflows, optimisez les opérations et évoluez plus rapidement avec nos solutions IA.'),
    (r'>Contact Us<', r'>Contactez-nous<'),
    (r'>Get your free automation audit<', r'>Obtenez votre audit d\'automatisation gratuit<'),

    # Is this You section
    (r'You need AI, but don’t <br> know where to start', r'Vous avez besoin d\'IA, mais ne savez <br> par où commencer'),
    (r'Scaling is hard <br> without automation', r'Difficile d\'évoluer <br> sans automatisation'),
    (r'High operational <br> costs reduce profits', r'Les coûts opérationnels <br> élevés réduisent les marges'),
    (r'Manual workflows <br> are slowing you down', r'Les flux manuels <br> vous ralentissent'),
    (r'Is This <span>You\?</span>', r'Est-ce <span>Vous ?</span>'),

    # Features Section
    (r'>// FEATURES<', r'>// FONCTIONNALITÉS<'),
    (r'Everything You Need to <br> Manage[\s\n]*Work Effortlessly', r'Tout ce dont vous avez besoin pour <br> Gérer le Travail Sans Effort'),
    (r'>Intelligent Orchestration<', r'>Orchestration Intelligente<'),
    (r'Route tasks to the right tools instantly\. Cognifox acts as the central brain that connects[\s\n]*your entire tech stack with simple logic\.', r'Acheminez les tâches vers les bons outils instantanément. Cognifox agit comme le cerveau central qui relie toute votre stack technologique grâce à une logique simple.'),
    (r'>Mission Control<', r'>Tour de Contrôle<'),
    (r'Monitor active agents, track ROI, and intervene in real-time\. Get full visibility into every[\s\n]*conversation from one command center\.', r'Surveillez les agents actifs, suivez le ROI et intervenez en temps réel. Obtenez une visibilité totale sur chaque conversation depuis un centre de commande unique.'),
    (r'>Instant Knowledge<', r'>Connaissance Instantanée<'),
    (r'Upload PDFs, URLs, or Docs\. Your agent trains on your proprietary company data in seconds,[\s\n]*not months\.', r'Importez des PDF, des URL ou des Docs. Votre agent se forme sur vos données d\'entreprise en quelques secondes, et non en plusieurs mois.'),
    (r'>Universal Compatibility<', r'>Compatibilité Universelle<'),
    (r'Works natively with the tools you already use\. Seamless integrations with HubSpot,[\s\n]*Salesforce, Slack, and 5,000\+ others\.', r'Fonctionne nativement avec les outils que vous utilisez déjà. Intégrations transparentes avec HubSpot, Salesforce, Slack et plus de 5 000 autres logiciels.'),
    (r'>Real-Time Pulse<', r'>Pouls en Temps Réel<'),
    (r'Get notified the second a lead converts, a payment processes, or a human is needed\. Never[\s\n]*miss a critical moment\.', r'Soyez informé dès qu\'un prospect convertit, qu\'un paiement est traité ou qu\'une intervention humaine est nécessaire. Ne manquez jamais un moment critique.'),

    # Sectors Section
    (r'>INDUSTRY SOLUTIONS<', r'>SOLUTIONS PAR SECTEUR<'),
    (r'>Built to Scale Across Every Sector<', r'>Conçu pour Évoluer dans Tous les Secteurs<'),
    (r'From healthcare compliance to automotive sales, our AI agents are pre-trained on[\s\n]*industry-specific[\s\n]*knowledge and workflows\. Deploy faster with templates designed for your business needs\.', r'De la conformité dans le domaine de la santé aux ventes automobiles, nos agents IA sont pré-entraînés sur les connaissances et les workflows spécifiques à votre secteur. Déployez plus rapidement grâce à des modèles conçus pour vos besoins.'),
    (r'>E-Commerce & Retail<', r'>E-Commerce et Retail<'),
    (r'Recover abandoned carts and personalize the shopping experience 24/7\. Turn casual[\s\n]*browsers into[\s\n]*loyal repeat customers on autopilot without increasing support staff\.', r'Récupérez les paniers abandonnés et personnalisez l\'expérience d\'achat 24h/24 et 7j/7. Transformez les simples visiteurs en clients fidèles et réguliers de manière automatisée, sans augmenter vos effectifs de support.'),
    (r'>Legal & Professional Services<', r'>Services Juridiques et Pro<'),
    (r'Automate client intake, document retrieval, and appointment scheduling\. Let your[\s\n]*partners[\s\n]*focus[\s\n]*on billable hours while AI handles the administrative heavy lifting\.', r'Automatisez l\'accueil des clients, la recherche de documents et la planification des rendez-vous. Permettez à vos associés de se concentrer sur les heures facturables, tandis que l\'IA gère les lourdeurs administratives.'),
    (r'>Hotels<', r'>Hôtellerie<'),
    (r'Provide a 5-star digital concierge experience at scale\. Handle bookings, room service[\s\n]*requests,[\s\n]*and guest amenities instantly, in any language your guests speak\.', r'Offrez une expérience de conciergerie digitale 5 étoiles à grande échelle. Gérez les réservations, les demandes de service d\'étage et les commodités des clients instantanément, dans toutes les langues parlées par vos visiteurs.'),
    (r'>Recruitment & HR<', r'>Recrutement et RH<'),
    (r'Screen thousands of resumes in seconds and schedule interviews automatically\. Our[\s\n]*agents[\s\n]*answer[\s\n]*candidate FAQs 24/7, ensuring you never miss top talent due to delays\.', r'Triez des milliers de CV en quelques secondes et planifiez automatiquement les entretiens. Nos agents répondent à la FAQ des candidats 24h/24 et 7j/7, garantissant que vous ne manquiez jamais les meilleurs talents pour cause de délais.'),
    (r'>Healthcare<', r'>Santé<'),
    (r'HIPAA-compliant patient engagement\. Automate appointment scheduling, prescription[\s\n]*refills, and triage to free up staff for patient care\.', r'Engagement patient conforme aux normes. Automatisez la prise de rendez-vous, le renouvellement d\'ordonnances et le tri afin de libérer le personnel pour les soins aux patients.'),
    (r'>Logistics & Supply Chain<', r'>Logistique et Supply Chain<'),
    (r'Track shipments and coordinate drivers instantly\. Our AI handles status updates and[\s\n]*dispatch routing 24/7 to keep your supply chain moving\.', r'Suivez les expéditions et coordonnez les chauffeurs instantanément. Notre IA gère les mises à jour de statut et le routage des dispatchs 24h/24 et 7j/7 pour maintenir votre chaîne d\'approvisionnement en mouvement.'),

    # Dashboard Showcase
    (r'Effortlessly customize <br> for your unique projects\.', r'Personnalisation sans effort <br> pour vos projets uniques.'),
    (r'Customization is key to making any project successful since every project[\s\n]*has its unique requirements and challenges\.', r'La personnalisation est essentielle au succès de tout projet, car chaque projet présente ses exigences et ses défis spécifiques.'),

    # Mobile Showcase
    (r'Custom Dashboards <br>Built for Your Vision\.', r'Tableaux de Bord Sur Mesure <br>Conçus pour Vous.'),
    (r'We design and deploy bespoke interfaces that adapt perfectly to your unique project[\s\n]*requirements,[\s\n]*ensuring a seamless experience on both desktop and mobile\.', r'Nous concevons et déployons des interfaces sur mesure qui s\'adaptent parfaitement aux besoins uniques de votre projet, garantissant une expérience fluide sur ordinateur comme sur mobile.'),
    (r'> Tailored Grid Layouts', r'> Mise en Page de Grille Sur Mesure'),
    (r'> Mobile-First Optimization', r'> Optimisation Mobile-First'),
    (r'> Cross-Platform Control', r'> Contrôle Multi-Plateforme'),
    (r'>GET YOUR CUSTOM DASHBOARD<', r'>OBTENEZ VOTRE BORD SUR MESURE<'),

    # Bento Section
    (r'>Why Visionary Brands Choose <br> Cognifox<', r'>Pourquoi les Marques Visionnaires Choisissent <br> Cognifox<'),
    (r'We don\'t just build softwaren?, we engineer digital ecosystems\.[\s\n]*From high-converting websites to invisible automation, we turn your manual operations into a scalable[\s\n]*growth engine\.', r'Nous ne nous contentons pas de créer des logiciels, nous concevons des écosystèmes digitaux. Des sites web à fort taux de conversion à l\'automatisation invisible, nous transformons vos opérations manuelles en un moteur de croissance évolutif.'),
    (r'>From Chaos to Clarity in Weeks<', r'>Du Chaos à la Clarté en Quelques Semaines<'),
    (r'We deploy custom digital infrastructures websites, automations, and CRMs that start generating[\s\n]*measurable ROI immediately\.', r'Nous déployons des infrastructures numériques personnalisées (sites web, automatisations et CRM) qui génèrent immédiatement un ROI mesurable.'),
    (r'>Monthly revenue<', r'>Revenu mensuel<'),
    (r'>Uncompromised Privacy<', r'>Confidentialité Sans Compromis<'),
    (r'Your data belongs to you\. We implement strict access controls and secure data handling protocols,[\s\n]*guaranteeing that your sensitive business intelligence is never exposed or shared\.', r'Vos données vous appartiennent. Nous appliquons des contrôles d\'accès stricts et des protocoles de gestion sécurisée des données, garantissant que vos informations commerciales sensibles ne sont jamais exposées ni partagées.'),
    (r'>Unmatched Operational Efficiency<', r'>Efficacité Opérationnelle Inégalée<'),
    (r'Our smart workflows run 24/7, eliminating human error and friction\.[\s\n]*We build systems that handle the heavy lifting so your team can focus on closing deals\.', r'Nos workflows intelligents fonctionnent 24h/24 et 7j/7, éliminant l\'erreur humaine et les frictions. Nous développons des systèmes qui gèrent les tâches lourdes pour que votre équipe puisse se concentrer sur la conclusion des ventes.'),
    (r'>Efficiency Boost<', r'>Gain d\'Efficacité<'),
    (r'>System Uptime<', r'>Disponibilité du Système<'),
    (r'>Conversion Rate<', r'>Taux de Conversion<'),
    (r'>Total Control & Visibility<', r'>Contrôle & Visibilité Totals<'),
    (r'Our custom dashboards give you real-time analytics and direct control over every automated process[\s\n]*and agent\.', r'Nos tableaux de bord personnalisés vous offrent des analyses en temps réel et un contrôle direct sur chaque processus automatisé et chaque agent.'),
    (r'>Real-Time Analytics<', r'>Analyses en Temps Réel<'),
    (r'>Lead Scoring<', r'>Scoring des Leads<'),
    (r'>Don\'t Just Compete<br>Dominate with Digital<br>Precision\.<', r'>Ne Vous Contentez Pas de Concourir<br>Dominez avec la Précision<br>Digitale.<'),

    # Framework Section
    (r'>THE COGNIFOX <br>[\s\n]*<span class="magic-text">FRAMEWORK</span><', r'>LE <span class="magic-text">CADRE</span> DE <br>\n                    TRAVAIL COGNIFOX<'),
    (r'>AUDIT & ANALYSIS<', r'>AUDIT & ANALYSE<'),
    (r'We dissect your current operations to pinpoint exactly where manual tasks are slowing you[\s\n]*down and where automation will drive the highest ROI\.', r'Nous disséquons vos opérations actuelles pour identifier précisément où les tâches manuelles vous ralentissent et où l\'automatisation générera le ROI le plus élevé.'),
    (r'>SOLUTION ARCHITECTURE<', r'>ARCHITECTURE DE SOLUTION<'),
    (r'We don\'t guess\. We engineer a bespoke digital roadmap designing the specific AI agents,[\s\n]*workflows, and custom interfaces your business needs\.', r'Nous ne faisons pas de devinettes. Nous concevons une feuille de route digitale sur mesure en élaborant les agents IA spécifiques, les workflows et les interfaces personnalisées dont votre entreprise a besoin.'),
    (r'>INTEGRATION & DEPLOYMENT<', r'>INTÉGRATION & DÉPLOIEMENT<'),
    (r'We bring your system to life\. Our team integrates the new digital workforce into your[\s\n]*existing tools with zero disruption to your daily business\.', r'Nous donnons vie à votre système. Notre équipe intègre la nouvelle main-d\'œuvre digitale dans vos outils existants avec zéro perturbation pour votre activité quotidienne.'),
    (r'>MONITOR & EVOLVE<', r'>SURVEILLANCE & ÉVOLUTION<'),
    (r'Launch is just day one\. We track real-time performance and continuously refine your[\s\n]*algorithms to ensure your efficiency compounds over time\.', r'Le lancement n\'est que le premier jour. Nous surveillons les performances en temps réel et affinons continuellement vos algorithmes pour garantir une efficacité exponentielle au fil du temps.'),

    # World Map Section
    (r'>Borderless Collaboration<', r'>Collaboration Sans Frontières<'),
    (r'We partner with ambitious businesses across the globe, delivering elite AI solutions regardless of[\s\n]*your location\.', r'Nous collaborons avec des entreprises ambitieuses à travers le monde, en fournissant des solutions IA d\'élite, quelle que soit votre localisation.'),

    # Blog Section
    (r'>Check our Latest <span class="highlight">Insights</span><', r'>Découvrez nos Dernières <span class="highlight">Actualités</span><'),
    (r'>The Death of the Static Form<', r'>La Fin du Formulaire Statique<'),
    (r'Here is why the static form is dying, and why intelligent voice agents are the new standard\.', r'Voici pourquoi le formulaire statique se meurt et pourquoi les agents vocaux intelligents sont la nouvelle norme.'),
    (r'>The Digital Foundation<', r'>Les Fondations Digitales<'),
    (r'Your website is no longer just a destination; it is the central nervous system of your entire[\s\n]*operation\.', r'Votre site web n\'est plus une simple destination ; il est le système nerveux central de l\'ensemble de votre opération.'),
    (r'>Digital Transformation 2\.0<', r'>Transformation Digitale 2.0<'),
    (r'Building a unified visual language that maintains consistency across global teams and[\s\n]*multiple products\.', r'Créer un langage visuel unifié qui maintient la cohérence entre les équipes mondiales et de multiples produits.'),
    (r'>Read All Articles →<', r'>Voir Tous les Articles →<'),

    (r'placeholder="Full Name"', r'placeholder="Nom complet"'),
    (r'placeholder="Email Address"', r'placeholder="Adresse email"'),
    (r'placeholder="Estimated Budget"', r'placeholder="Budget estimé"'),
    (r'placeholder="Tell us about your project\.\.\."', r'placeholder="Parlez-nous de votre projet..."'),
    (r'>Submit Request<', r'>Soumettre la demande<')
]

for old, new in replacements:
    content = re.sub(old, new, content, flags=re.IGNORECASE)

with open(file_path, 'w', encoding='utf-8') as file:
    file.write(content)
print("Updated automation.html")
