#!/usr/bin/env python3
"""Fill real developer/contact details in the HTML drafts; no network access."""
import argparse, html, re
from pathlib import Path
from urllib.parse import urlparse
from datetime import date
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--developer',required=True,help='Real developer name or legal entity')
p.add_argument('--email',required=True,help='Real monitored support email')
p.add_argument('--effective-date',required=True,help='YYYY-MM-DD')
p.add_argument('--app-store-url',default='',help='Optional real https://apps.apple.com/ link, after release')
a=p.parse_args()
if not re.fullmatch(r'[^\s<>@]+@[^\s<>@]+\.[^\s<>@]+',a.email): p.error('Invalid email')
try: date.fromisoformat(a.effective_date)
except ValueError: p.error('Use YYYY-MM-DD')
if a.app_store_url:
 u=urlparse(a.app_store_url)
 if u.scheme!='https' or u.netloc!='apps.apple.com' or not u.path: p.error('Use a real https://apps.apple.com/ URL')
root=Path(__file__).resolve().parent
for f in root.rglob('*.html'):
 s=f.read_text(encoding='utf-8'); zh=f.parent.name=='zh'
 s=s.replace('DEVELOPER_NAME_PENDING',html.escape(a.developer)).replace('EFFECTIVE_DATE_PENDING',html.escape(a.effective_date))
 email=html.escape(a.email,quote=True); label='联系邮箱：' if zh else 'Support email: '
 s=re.sub(r'<!-- CONTACT_START -->.*?<!-- CONTACT_END -->',lambda m:f'<!-- CONTACT_START --><p class="contact">{label}<a href="mailto:{email}">{email}</a></p><!-- CONTACT_END -->',s,flags=re.S)
 if a.app_store_url:
  url=html.escape(a.app_store_url,quote=True); label='在 App Store 下载' if zh else 'Download on the App Store'
  s=re.sub(r'<!-- STORE_CTA_START -->.*?<!-- STORE_CTA_END -->',lambda m:f'<!-- STORE_CTA_START --><a class="btn primary" href="{url}">{label}</a><!-- STORE_CTA_END -->',s,flags=re.S)
 f.write_text(s,encoding='utf-8')
print('Contact details configured. Manually review and update all pre-release notices and policy claims before publication. Developer/date placeholders are replaced once; keep a clean copy for later edits.')
