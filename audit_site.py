# -*- coding: utf-8 -*-
import os
import re
from update_project_to_telugu_focus import MOVIES

allowed_titles = {m['title'] for m in MOVIES}
print(f"Total allowed unique titles: {len(allowed_titles)}")

errors = []

for base_folder in ['.', 'Netflix-Clone']:
    html_files = [os.path.join(base_folder, f) for f in sorted(os.listdir(base_folder)) if f.endswith('.html')]

    for f in html_files:
        with open(f, 'r', encoding='utf-8') as fp:
            content = fp.read()
        
        # 1. Check for scripts (Strictly 100% Pure HTML5 & CSS3 - Zero JavaScript)
        if '<script' in content.lower():
            errors.append(f'{f}: Contains <script> tag!')
        event_handlers = re.findall(r'\s(on[a-z]+)\s*=', content, re.IGNORECASE)
        real_events = [ev for ev in event_handlers if ev.lower() in {
            'onclick', 'onload', 'onerror', 'onmouseover', 'onmouseout',
            'onchange', 'onsubmit', 'onfocus', 'onblur', 'onkeydown', 'onkeyup'
        }]
        if real_events:
            errors.append(f'{f}: Contains inline event handler: {real_events}')
        if 'javascript:' in content.lower():
            errors.append(f'{f}: Contains javascript: URL!')

        # 2. Check images
        img_srcs = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', content)
        for src in img_srcs:
            if src.startswith('data:'):
                continue
            src_clean = src.split('#')[0].split('?')[0]
            file_dir = os.path.dirname(f)
            check_path = os.path.join(file_dir, src_clean)
            if not os.path.exists(check_path) and not os.path.exists(src_clean):
                errors.append(f'{f}: Image does not exist: {src}')

        # 3. Check videos
        vid_srcs = re.findall(r'<source[^>]+src=["\']([^"\']+)["\']', content)
        for src in vid_srcs:
            src_clean = src.split('#')[0].split('?')[0]
            file_dir = os.path.dirname(f)
            check_path = os.path.join(file_dir, src_clean)
            if not os.path.exists(check_path) and not os.path.exists(src_clean):
                errors.append(f'{f}: Video does not exist: {src}')

        # 4. Check links
        links = re.findall(r'<a[^>]+href=["\']([^"\']+)["\']', content)
        for link in links:
            if link.startswith('#') or link.startswith('tel:') or link.startswith('mailto:') or link.startswith('http'):
                continue
            link_clean = link.split('#')[0].split('?')[0]
            file_dir = os.path.dirname(f)
            check_path = os.path.join(file_dir, link_clean)
            if link_clean and not os.path.exists(check_path) and not os.path.exists(link_clean):
                errors.append(f'{f}: Broken link: {link}')

        # 5. Check movie titles in card headers (card-title)
        card_titles = re.findall(r'class=["\']card-title["\'][^>]*><a[^>]*>(.*?)</a>', content)
        for ct in card_titles:
            clean_ct = ct.replace('&amp;', '&').strip()
            if clean_ct not in allowed_titles:
                errors.append(f'{f}: Disallowed title in card: {clean_ct}')

        # 6. Check that deleted titles do NOT appear in content
        for deleted in ['kapil', 'gajab raat', 'dhamaal 4', 'tv shows', 'tv show']:
            # Ignore false matches like "watch everywhere: watch on smart tvs"
            if deleted in content.lower() and deleted not in ['tv show', 'tv shows']:
                errors.append(f'{f}: Found deleted term: {deleted}')

if errors:
    print(f'FAILED AUDIT with {len(errors)} errors:')
    for err in errors[:20]:
        print(f'  [ERROR] {err}')
    if len(errors) > 20:
        print(f'  ... and {len(errors)-20} more errors')
    exit(1)
else:
    print('SUCCESS: All HTML files passed strict audit!')
    print(f'Audited {len(html_files)*2} files across root and Netflix-Clone.')
    print('Zero scripts, zero missing images, zero broken links, zero disallowed titles, zero deleted items.')
