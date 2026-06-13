import re

file_path = "c:/Users/pc/OneDrive/Desktop/website redesign/fr/web-development.html"
with open(file_path, 'r', encoding='utf-8') as file:
    content = file.read()

replacements = [
    # Metadata & Head
    (r'<html lang="en">', r'<html lang="fr-MA">'),
    (r'content="High-performance web development and digital ecosystems\. We design and build websites that convert, scale, and lead your industry\."', r'content="Développement web haute performance et écosystèmes digitaux. Nous concevons et créons des sites web qui convertissent, évoluent et dominent votre secteur."'),
    (r'<title>Web Development \| Cognifox</title>', r'<title>Développement Web | Cognifox</title>'),
    (r'content="Build your digital foundation with high-performance web solutions\."', r'content="Construisez vos fondations digitales avec des solutions web haute performance."'),
    
    # Path Fixes for external assets (lazy replace only those without http prefix)
    (r'href="style\.css\?v=6"', r'href="../style.css?v=6"'),
    (r'href="css/mobile-nav\.css"', r'href="../css/mobile-nav.css"'),
    (r'src="images/logo\.png"', r'src="../images/logo.png"'),
    (r'src="images/webdesign\.mp4"', r'src="../images/webdesign.mp4"'),
    (r'src="images/WEB3\.png"', r'src="../images/WEB3.png"'),
    (r'src="images/SproutLearn \(4\)\.jpg"', r'src="../images/SproutLearn (4).jpg"'),
    (r'src="images/SproutLearn \(1\)\.jpg"', r'src="../images/SproutLearn (1).jpg"'),
    (r'src="images/security\.jpg"', r'src="../images/security.jpg"'),
    (r'src="images/shape\.png"', r'src="../images/shape.png"'),
    (r'src="js/main\.js"', r'src="../js/main.js"'),
    (r'src="js/animations\.js"', r'src="../js/animations.js"'),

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
    (r'(<div class="nav-actions flex items-center">)', r'<!-- Language Switcher -->\n                <div class="flex items-center gap-2 bg-white/5 border border-white/10 rounded-full px-2 py-1 backdrop-blur-sm mr-2">\n                    <a href="../web-development.html" class="text-[10px] font-medium tracking-tighter text-white/50 hover:text-white transition-colors px-2 py-1">EN</a>\n                    <a href="web-development.html" class="text-[10px] font-bold tracking-tighter text-white bg-white/10 rounded-full px-2 py-1">FR</a>\n                </div>\n                \g<1>'),

    # Hero Section
    (r'High-Performance <br>[\s\n]*Web Development <br>[\s\n]*for Scalable Growth\.', r'Développement Web <br>\n                    Haute Performance <br>\n                    pour la Croissance.'),
    (r'We craft high-performance websites designed to convert and scale\. <br>[\s\n]*Unlimited design, one simple plan\. Elevate your brand effortlessly\.', r'Nous concevons des sites web haute performance faits pour convertir et évoluer. <br>\n                    Design premium, approche simple. Propulsez votre marque sans effort.'),
    (r'>\s*Start Your Growth\s*<', r'>Démarrer Votre Croissance<'),

    # Statement Section
    (r'We build websites that <span class="highlight">work overtime</span>', r'Nous créons des sites web qui <span class="highlight">travaillent sans relâche</span>'),
    (r'so you don\'t have to\.', r'pour que vous n\'ayez pas à le faire.'),

    # Web3 Showcase 1
    (r'>High-Impact Digital Design<', r'>Design Digital à Fort Impact<'),
    (r'In a digital-first world, your website is more than just a storefront—it\'s your[\s\n]*most powerful sales asset\. We engineer data-driven interfaces that blend human psychology with[\s\n]*high-performance aesthetics to command attention and build trust\.', r'Dans un monde axé sur le digital, votre site web est plus qu\'une simple vitrine : c\'est votre outil de vente le plus puissant. Nous concevons des interfaces basées sur les données qui allient psychologie humaine et esthétique haute performance pour capter l\'attention et instaurer la confiance.'),
    (r'>Conversion-Focused UX<', r'>UX Axée sur la Conversion<'),
    (r'We map seamless user journeys that eliminate friction and drive measurable engagement\.', r'Nous créons des parcours utilisateurs fluides qui éliminent les frictions et génèrent un engagement mesurable.'),
    (r'>Scalable Design Systems<', r'>Systèmes de Design Évolutifs<'),
    (r'Modular components built for absolute brand consistency and effortless growth\.', r'Des composants modulaires conçus pour une cohérence de marque absolue et une croissance sans effort.'),

    # Web3 Showcase 2 (Webflow)
    (r'>Webflow Development<', r'>Développement Webflow<'),
    (r'We engineer high-performance Webflow websites that bridge the gap between[\s\n]*stunning design and technical excellence\. Our process focuses on clean architecture, lightning-fast[\s\n]*load times, and a structure built to scale\.', r'Nous développons des sites Webflow haute performance qui font le lien entre un design percutant et l\'excellence technique. Notre processus se concentre sur une architecture propre, des temps de chargement ultra-rapides et une structure conçue pour évoluer.'),
    (r'>Desktop-to-Mobile Perfection<', r'>Perfection sur Ordinateur et Mobile<'),
    (r'We meticulously optimize every component to ensure your website transitions seamlessly[\s\n]*between devices, maintaining a premium look and feel on both desktop and mobile\.', r'Nous optimisons méticuleusement chaque composant pour que votre site web s\'adapte parfaitement à tous les appareils, conservant un aspect et une ergonomie premium sur ordinateur comme sur mobile.'),
    (r'>Strategic Front-End Development<', r'>Développement Front-End Stratégique<'),
    (r'Applying the latest CSS frameworks and best practices to build robust, modern interfaces[\s\n]*that are as powerful under the hood as they are beautiful on the surface\.', r'Nous appliquons les derniers frameworks CSS et les meilleures pratiques pour construire des interfaces modernes et robustes, aussi performantes en coulisses que belles en surface.'),

    # Extra Services
    (r'>Our Extended Capabilities<', r'>Nos Capacités Étendues<'),
    (r'Beyond engineering, we provide the technical foundations required to dominate your digital market\.', r'Au-delà de l\'ingénierie technique, nous posons les fondations nécessaires pour vous permettre de dominer votre marché numérique.'),
    (r'>SEO Engineering<', r'>Ingénierie SEO<'),
    (r'We don\'t just add keywords; we build technical SEO into the site\'s architecture for long-term[\s\n]*search dominance\.', r'Nous ne nous contentons pas d\'ajouter des mots-clés ; nous intégrons le SEO technique dans l\'architecture du site pour une domination sur le long terme.'),
    (r'>Website Redesign<', r'>Refonte de Sites Web<'),
    (r'Transforming outdated platforms into modern, high-performance assets that reflect your current[\s\n]*brand evolution\.', r'Transformer des plateformes obsolètes en interfaces modernes et ultra-performantes qui reflètent l\'évolution de votre marque.'),
    (r'>Speed Optimization<', r'>Optimisation de la Vitesse<'),
    (r'Precision tuning of core vitals to ensure lightning-fast load times and zero user drop-offs\.', r'Un réglage précis des indicateurs clés (Core Vitals) pour garantir des temps de chargement ultra-rapides et éviter les abandons.'),
    (r'>Technical Integration<', r'>Intégration Technique<'),
    (r'Connecting your frontend to CRMs, APIs, and bespoke backend systems for a seamless operational[\s\n]*flow\.', r'Connecter votre front-end aux CRM, API et systèmes back-end sur mesure pour un flux opérationnel d\'une fluidité totale.'),
    (r'>Data Attribution<', r'>Attribution des Données<'),
    (r'Advanced tracking setups that provide crystal-clear visibility into user behavior and conversion[\s\n]*ROI\.', r'Des configurations de suivi avancées qui offrent une visibilité claire sur le comportement des utilisateurs et le ROI de vos conversions.'),
    (r'>GEO & AI Visibility<', r'>Visibilité GEO & IA<'),
    (r'Optimizing your digital footprint for LLMs and Generative Engines like SearchGPT so your brand is[\s\n]*the first AI-recommended choice\.', r'Optimiser votre empreinte numérique pour les LLM et les Moteurs Génératifs tels que SearchGPT, afin que votre marque soit le premier choix recommandé par les IA.'),

    # AI Banner
    (r'>The Future of the Web <br>is Intelligent<', r'>L\'Avenir du Web <br>est Intelligent<'),

    # Process
    (r'>Our Process<', r'>Notre Processus<'),
    (r'Methodical execution, measurable results\.<br>We bridge the gap from strategy to scale through[\s\n]*a<br><span style="color:#ddd">meticulous five-phase engineering cycle\.</span>', r'Exécution méthodique, résultats mesurables.<br>Nous faisons le pont entre stratégie et montée en charge grâce à un<br><span style="color:#ddd">cycle d\'ingénierie méticuleux en cinq phases.</span>'),
    (r'>Learn more<', r'>En savoir plus<'),
    (r'<div class="service-name">Discovery</div>', r'<div class="service-name">Découverte</div>'),
    (r'We dissect your business goals and user psychology to map out a technical[\s\n]*blueprint that guarantees market fit and high conversion potential\.', r'Nous analysons vos objectifs commerciaux et la psychologie des utilisateurs pour concevoir un plan technique garantissant l\'adéquation au marché et un fort potentiel de conversion.'),
    (r'<div class="service-name">Design</div>', r'<div class="service-name">Conception</div>'),
    (r'Crafting distinct, high-performance interfaces that bridge the gap between brand[\s\n]*emotion and functional utility to drive lasting trust\.', r'Création d\'interfaces distinctes et performantes qui font le lien entre l\'émotion liée à la marque et l\'utilité fonctionnelle, instaurant une confiance durable.'),
    (r'<div class="service-name">Develop</div>', r'<div class="service-name">Développement</div>'),
    (r'Clean-code implementation of your design ecosystem, ensuring every component is[\s\n]*fast, responsive, and built for conversion\.', r'Implémentation au code irréprochable de votre écosystème de design, pour garantir des composants rapides, responsives et conçus pour la conversion.'),
    (r'<div class="service-name">Optimise</div>', r'<div class="service-name">Optimisation</div>'),
    (r'Data-driven tuning of your digital engine—optimizing core vitals and search[\s\n]*visibility for a maximum competitive edge\.', r'Ajustement de votre moteur digital basé sur les données : optimisation des indicateurs clés (Core Vitals) et de la visibilité pour un avantage concurrentiel maximal.'),
    (r'<div class="service-name">Scale</div>', r'<div class="service-name">Montée en Charge</div>'),
    (r'Transforming your website into a scalable asset by integrating powerful[\s\n]*workflows and resilient AI-driven growth strategies\.', r'Transformation de votre site web en une plateforme évolutive par l\'intégration de workflows puissants et de stratégies de croissance robustes basées sur l\'IA.'),

    # Bento Section
    (r'>Why the Most Ambitious <br> Brands Build with Cognifox<', r'>Pourquoi les Marques Ambitieuses <br> Construisent avec Cognifox<'),
    (r'We don\'t just build websites; we engineer digital ecosystems\. From high-converting platforms to invisible[\s\n]*automation, we transform your manual operations into a scalable growth engine\.', r'Nous ne construisons pas seulement des sites web ; nous concevons des écosystèmes digitaux. Des plateformes à fort taux de conversion à l\'automatisation invisible, nous transformons vos processus manuels en un moteur de croissance évolutif.'),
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

    # Contact Section embedded
    (r'>Contact<', r'>Contact<'),
    (r'>Get in touch<', r'>Contactez-nous<'),
    (r'Have questions or ready to transform your business with AI automation\?', r'Vous avez des questions ou vous êtes prêt à transformer votre entreprise avec l\'automatisation IA ?'),
    (r'>Email us<', r'>Envoyez-nous un email<'),
    (r'>Call us<', r'>Appelez-nous<'),
    (r'>Our location<', r'>Notre adresse<'),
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
print("Updated web-development.html")
