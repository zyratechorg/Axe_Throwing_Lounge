import os, re
import glob

new_logo = '''<svg width="45" height="45" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg" class="me-2">
          <defs>
            <linearGradient id="brandGrad" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#FF5E00" />
              <stop offset="50%" stop-color="#FF8C32" />
              <stop offset="100%" stop-color="#FFD600" />
            </linearGradient>
            <filter id="glow">
              <feGaussianBlur stdDeviation="3" result="blur" />
              <feComposite in="SourceGraphic" in2="blur" operator="over" />
            </filter>
          </defs>

          <!-- Outer Polygon - Premium geometric shape -->
          <polygon points="50,5 90,25 90,75 50,95 10,75 10,25" fill="#121318" stroke="url(#brandGrad)" stroke-width="3" filter="url(#glow)"/>
          
          <!-- Inner Geometry -->
          <polygon points="50,15 80,32 80,68 50,85 20,68 20,32" stroke="rgba(255, 140, 50, 0.4)" stroke-width="1.5" fill="none"/>
          
          <!-- Bold 'A' element -->
          <path d="M50 25 L25 75 H38 L50 50 L62 75 H75 L50 25 Z" fill="#FFFFFF"/>
          
          <!-- Stylized Axe Blade as the crossbar of the 'A' -->
          <path d="M20 50 Q35 40 50 55 Q65 40 80 50 L75 62 Q65 52 50 67 Q35 52 25 62 Z" fill="url(#brandGrad)"/>
        </svg>'''

pattern = re.compile(r'<svg width="45" height="45" viewBox="0 0 100 100" fill="none" xmlns="http://www\.w3\.org/2000/svg" class="me-2">.*?</svg>', re.DOTALL)

for filepath in glob.glob('*.html'):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = pattern.sub(new_logo, content)
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f'Updated {filepath}')
