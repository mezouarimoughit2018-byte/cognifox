import os
import re

fr_dir = "fr"

standard_links = """    <link rel="alternate" hreflang="x-default" href="https://cognifoxai.com/">
    <link rel="alternate" hreflang="en" href="https://cognifoxai.com/">
    <link rel="alternate" hreflang="fr-MA" href="https://cognifoxai.com/fr/">"""

for filename in os.listdir(fr_dir):
    if filename.endswith(".html"):
        filepath = os.path.join(fr_dir, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # 1. Ensure <html lang="fr-MA">
        content = re.sub(r'<html\s+lang="[^"]+">', '<html lang="fr-MA">', content, flags=re.IGNORECASE)
        
        # 2. Add or replace hreflang tags
        # First, remove any existing link rel="alternate"
        content = re.sub(r'<link[^>]*hreflang[^>]*>', '', content, flags=re.IGNORECASE)
        
        # Strip out existing standard links if we appended multiple times by accident
        content = content.replace(standard_links + '\n', '')
        content = content.replace(standard_links, '')

        # Insert exactly before </head>
        content = re.sub(r'</head>', standard_links + '\n</head>', content, flags=re.IGNORECASE)

        # Cleanup multiple empty lines
        content = re.sub(r'\n\s*\n\s*\n', '\n\n', content)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

print("Standardized lang and hreflang in fr/ HTML files.")
