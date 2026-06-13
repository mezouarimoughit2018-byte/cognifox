import os

base_dir = r"c:/Users/pc/OneDrive/Desktop/website redesign"

en_html = """
            <!-- Language Switcher -->
            <div
                class="flex items-center gap-2 bg-white/5 border border-white/10 rounded-full px-2 py-1 backdrop-blur-sm mr-2">
                <a href="{en_link}"
                    class="text-[10px] font-bold tracking-tighter text-white bg-white/10 rounded-full px-2 py-1">EN</a>
                <a href="{fr_link}"
                    class="text-[10px] font-medium tracking-tighter text-white/50 hover:text-white transition-colors px-2 py-1">FR</a>
            </div>"""

fr_html = """
            <!-- Language Switcher -->
            <div
                class="flex items-center gap-2 bg-white/5 border border-white/10 rounded-full px-2 py-1 backdrop-blur-sm mr-2">
                <a href="{en_link}"
                    class="text-[10px] font-medium tracking-tighter text-white/50 hover:text-white transition-colors px-2 py-1">EN</a>
                <a href="{fr_link}"
                    class="text-[10px] font-bold tracking-tighter text-white bg-white/10 rounded-full px-2 py-1">FR</a>
            </div>"""

def process_file(filepath, is_fr, is_component):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # If it's the index.html or component, we handle links differently
    basename = os.path.basename(filepath)
    
    # If the file doesn't have the nav-right-alignment div, skip it
    target_str = 'class="flex items-center gap-4 z-50 nav-right-alignment"'
    if target_str not in content:
        # Check if it has the mobile menu or something
        return
    
    if 'Language Switcher' in content:
        # Already has it
        return
        
    print(f"Modifying {filepath}")
    
    if is_fr:
        if is_component:
            en_link = "../index.html"
            fr_link = "index.html"
        else:
            en_link = f"../{basename}"
            fr_link = f"{basename}"
        html_to_insert = fr_html.format(en_link=en_link, fr_link=fr_link)
    else:
        if is_component:
            en_link = "index.html"
            fr_link = "fr/index.html"
        else:
            en_link = f"{basename}"
            fr_link = f"fr/{basename}"
        html_to_insert = en_html.format(en_link=en_link, fr_link=fr_link)
        
    idx = content.find(target_str)
    insert_idx = content.find('>', idx) + 1
    
    new_content = content[:insert_idx] + "\n" + html_to_insert + "\n" + content[insert_idx:]
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)

for root, dirs, files in os.walk(base_dir):
    rel_path = os.path.relpath(root, base_dir)
    # only care about base_dir and base_dir/fr
    if rel_path == '.':
        is_fr = False
    elif rel_path == 'fr':
        is_fr = True
    else:
        continue
        
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            is_component = ('component' in file)
            process_file(filepath, is_fr, is_component)

print("Done")
