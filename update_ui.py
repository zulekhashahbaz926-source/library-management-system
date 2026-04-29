import os
import glob

files = glob.glob('*.py')

def replace_in_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Backgrounds
    content = content.replace('bg="#F8FAFC"', 'bg="#E3F2FD"')
    
    # Titles
    content = content.replace('fg="#0F172A"', 'fg="#0D47A1"')
    
    # Fonts
    content = content.replace('"Helvetica"', '"Segoe UI"')
    
    # Button Colors (More professional shades)
    content = content.replace('bg="#4CAF50"', 'bg="#2E7D32"') # Green -> Darker Green
    content = content.replace('bg="#FF9800"', 'bg="#F57C00"') # Orange -> Darker Orange
    content = content.replace('bg="#F44336"', 'bg="#D32F2F"') # Red -> Darker Red
    content = content.replace('bg="#2196F3"', 'bg="#1976D2"') # Blue -> Darker Blue
    content = content.replace('bg="#9C27B0"', 'bg="#7B1FA2"') # Purple
    content = content.replace('bg="#00BCD4"', 'bg="#0097A7"') # Cyan
    content = content.replace('bg="#607D8B"', 'bg="#455A64"') # Blue Grey
    content = content.replace('bg="#90CAF9"', 'bg="#BBDEFB"') # Lighter Blue for back/logout
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

for file in files:
    if file.startswith('ui_') or file == 'main.py':
        replace_in_file(file)
        
print("UI updated successfully.")
