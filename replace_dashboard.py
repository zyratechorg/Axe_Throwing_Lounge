import os
import glob
import re

html_files = glob.glob('*.html')

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Add Dashboard link next to Contact in desktop nav
    # The existing Contact link is: <li class="nav-item"><a class="nav-link" href="contact.html">Contact</a></li>
    content = re.sub(
        r'(<li class="nav-item"><a class="nav-link" href="contact\.html">Contact</a></li>)',
        r'\1\n          <li class="nav-item"><a class="nav-link" href="dashboard.html">Dashboard</a></li>',
        content
    )

    # 2. Add Dashboard link next to Contact in mobile nav
    content = re.sub(
        r'(<li class="nav-item my-2"><a class="nav-link" href="contact\.html">Contact</a></li>)',
        r'\1\n        <li class="nav-item my-2"><a class="nav-link" href="dashboard.html">Dashboard</a></li>',
        content
    )

    # 3. Remove Dashboard icon from desktop header action group
    content = re.sub(
        r'<a href="dashboard\.html" class="btn-icon d-none d-lg-inline-flex" aria-label="Dashboard" title="Dashboard">\s*<i class="fa-solid fa-circle-user fs-5"></i>\s*</a>',
        '',
        content
    )

    # 4. Remove Dashboard icon from mobile action group
    content = re.sub(
        r'<a href="dashboard\.html" class="btn-icon" aria-label="Dashboard" title="Dashboard">\s*<i class="fa-solid fa-circle-user fs-5"></i>\s*</a>',
        '',
        content
    )

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print(f"Updated {file}")

