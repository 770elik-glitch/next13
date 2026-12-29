#!/usr/bin/env python3
"""Build a shliach's personal site from the live index.html.
usage: make_site.py config.json out_dir [--single]   (--single = one self-contained html for preview)
config: slug,name,first,role,area,phone,photo,about[],years?,meetings?,testimonials?[{family,pull,text}],demo?"""
import json,re,sys,html,base64,shutil,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]
cfg=pathlib.Path(sys.argv[1]);C=json.loads(cfg.read_text());out=pathlib.Path(sys.argv[2]);single='--single' in sys.argv
e=lambda s:html.escape(s,quote=True)
s=(ROOT/'index.html').read_text()
def rep(a,b,n=None):
    global s
    k=s.count(a)
    if k==0 or (n and k!=n):raise SystemExit(f'expected text changed in index.html ({k}): {a[:60]}')
    s=s.replace(a,b)
def rx(p,b):
    global s
    s,k=re.subn(p,lambda m:b,s,flags=re.S)
    if k!=1:raise SystemExit(f'pattern matched {k}: {p[:60]}')
name,area=e(C['name']),e(C['area']);ph=re.sub(r'\D','',C['phone']);intl='972'+ph[1:]
rx(r'<img src="assets/elisha\.jpg"[^>]*>',f'<img src="photo.jpg" alt="{name}, {e(C["role"])}">')
rx(r'(?<=<h2>מי יוצא איתו למסע\?</h2>).*?(?=<a class="btn btn-primary" href="#" data-whatsapp data-cta="elisha-meet">)','\n          '+'\n          '.join(f'<p>{e(p)}</p>' for p in C['about'])+'\n          ')
T=C.get('testimonials') or []
if T:
    cards=''.join(f'<article class="family-card" id="family-{i}"><div class="family-body"><p class="family-pull">"{e(t["pull"])}"</p><h3>{e(t["family"])}</h3><div class="family-quote" id="family-text-{i}">{e(t["text"])}</div><div class="family-action"><button type="button" class="read-family" aria-expanded="false" aria-controls="family-text-{i}" hidden>להמשך קריאה <span aria-hidden="true">▾</span></button></div></div></article>' for i,t in enumerate(T,1))
    dots=''.join(f'<button type="button" aria-label="המלצה {i}"></button>' for i in range(1,len(T)+1))
    rx(r'<div class="family-grid".*?(?=</section>)',f'<div class="family-grid" aria-label="המלצות הורים">{cards}</div><div class="family-dots">{dots}</div></div>')
    s=s.replace('</style>','.family-card,.family-card:first-child{display:flex!important;grid-column:auto!important}.family-grid{grid-template-columns:repeat(auto-fit,minmax(280px,1fr))!important}</style>',1)
else:
    rx(r'<section class="section testimonials-section.*?</section>','')
    rep('<a href="#testimonials">המלצות</a>','',2)
    rep('<span>המלצות רבות</span>','<span>13 תחנות</span>',1)
    rx(r"<script>\s*\(\(\) => \{\s*const grid=document\.querySelector\('\.family-grid'\).*?</script>",'')
    s=s.replace('<section class="section anchor" id="stations">','<section class="section anchor sky" id="stations">',1)
    s=s.replace('<section class="section anchor sky" id="stays">','<section class="section anchor" id="stays">',1)
rep('<span>14 שנות ניסיון</span>',f'<span>{e(C["years"])}</span>' if C.get('years') else '<span>ליווי אישי</span>',1)
s=s.replace(' הרב אלישע קצבי, 14 שנות ניסיון.',f' {name}.')
rep('על אלישע',f'על {e(C["first"])}',2)
rep('הרב אלישע קצבי, שליח חב"ד ברמת אביב',f'{name}, {e(C["role"])}',1)
rep('שלום אלישע',f'שלום {e(C["first"])}',1)
rep('המפגשים מתקיימים ברמת אביב, ואפשר גם בבית הנער, בתיאום מראש.',e(C.get('meetings') or f'המפגשים מתקיימים ב{C["area"]}, ואפשר גם בבית הנער, בתיאום מראש.'),1)
rep('activityArea: "רמת אביב"',f'activityArea: "{area}"',1)
rep('ברמת אביב',f'ב{area}')
rep('972542577050',intl,1);rep('0542577050',ph,1);rep('054-257-7050',f'{ph[:3]}-{ph[3:]}',1)
rep('elisha','about')
bad=[w for w in('אלישע','קצבי','אליאנס','רמת אביב','2577050','elisha') if w in s]
if bad:raise SystemExit(f'leftovers: {bad}')
if C.get('demo'):s=s.replace('<meta name="theme-color"','<meta name="robots" content="noindex,nofollow">\n  <meta name="theme-color"',1)
photo=(cfg.parent/C['photo'])
out.mkdir(parents=True,exist_ok=True)
if single:
    b=lambda p:'data:image/'+('png' if p.suffix=='.png' else 'jpeg')+';base64,'+base64.b64encode(p.read_bytes()).decode()
    s=s.replace('photo.jpg',b(photo)).replace('assets/next13-logo.png',b(ROOT/'assets/next13-logo.png')).replace('assets/journey-map.jpg?v=3',b(ROOT/'assets/journey-map.jpg'))
    s=s.replace('href="/game/"','href="https://next13.co.il/game/"')
else:
    s=s.replace('"assets/','"/assets/');shutil.copy(photo,out/'photo.jpg')
(out/'index.html').write_text(s);print('ok',out/'index.html',len(s))
