"""Build the static portfolio from projects.json. Python 3; no dependencies."""
from pathlib import Path
from html import escape
from urllib.parse import urlsplit
import json,re,shutil
ROOT=Path(__file__).resolve().parent
CATS=[('analytics','Data & Analytics','Datos y analítica','Forecasting, pricing, retail and business intelligence.','Pronósticos, precios, retail e inteligencia de negocios.'),('video','Video Editing','Edición audiovisual','Short-form video, YouTube, podcasts and advertising.','Videos cortos, YouTube, podcasts y publicidad.'),('design','Visual Design','Diseño visual','Social content, presentations and editorial design.','Contenido para redes, presentaciones y diseño editorial.'),('operations','Digital Operations','Operaciones digitales','Spreadsheets, administrative support and research.','Hojas de cálculo, asistencia administrativa e investigación.')]
C={c[0]:c for c in CATS}
def e(x): return escape(str(x),quote=True)
def t(en,es,tag='span',attrs=''): return f'<{tag} data-en="{e(en)}" data-es="{e(es)}"{attrs}>{e(en)}</{tag}>'
def tr(obj,tag='span',attrs=''): return t(obj['en'],obj['es'],tag,attrs)
def local(url,label): return f'<a href="{e(url)}" data-local="{e(url)}">{label}</a>'
def external(url,label): return f'<a href="{e(url)}" target="_blank" rel="noopener noreferrer">{label}</a>'
def url_ok(u): return isinstance(u,str) and urlsplit(u).scheme=='https' and bool(urlsplit(u).netloc)
def src_ok(u): return url_ok(u) or (isinstance(u,str) and re.fullmatch(r'assets/media/[A-Za-z0-9_./-]+',u) and '..' not in u.split('/') and (ROOT/u).is_file())
def src_rel(u,prefix): return u if url_ok(u) else prefix+u
projects=json.loads((ROOT/'projects.json').read_text())
assert len({p['slug'] for p in projects})==len(projects),'Duplicate slugs'
assert len({p['id'] for p in projects})==len(projects),'Duplicate IDs'
for p in projects:
 assert re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',p['slug']) and p['collection'] in C and p['status'] in ('draft','published'),p['id']
 if p['status']=='published':
  for k in ('title','category','description','result','limitations'):
   assert all(p[k][l].strip() for l in ('en','es')),f"{p['id']}: complete {k}"
  assert p['links'] or p['media'] or p.get('exhibit_html'),f"{p['id']}: evidence required"
  for link in p['links']: assert url_ok(link['url']) and all(link['label'][l].strip() for l in ('en','es')),p['id']
  for m in p['media']:
   assert m['type'] in ('image','video') and src_ok(m['src']) and all(m['caption'][l].strip() for l in ('en','es')),p['id']
   if m['type']=='video' and m.get('poster'): assert src_ok(m['poster']),p['id']
  if p.get('thumbnail'): assert src_ok(p['thumbnail']),p['id']
  if p['collection']!='analytics':
   assert p.get('qa_approved') is True and p.get('rights_approved') is True,f"{p['id']}: QA and rights approval required"
visible=[p for p in projects if p['status']=='published']
def layout(en,es,body,prefix=''):
 home=prefix+'index.html'; nav=''.join([local(home+'#work',t('Work','Proyectos')),local(home+'#practice',t('Services','Servicios')),local(home+'#about',t('About','Perfil'))])
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#f8f6f0"><meta name="title-en" content="{e(en)}"><meta name="title-es" content="{e(es)}"><title>{e(en)}</title><link rel="stylesheet" href="{prefix}assets/site.css"></head><body><a class="skip" href="#main">{t('Skip to content','Saltar al contenido')}</a><header><nav class="wrap" aria-label="Navigation / Navegación"> <a class="identity" data-local="{home}" href="{home}">Carlos Segura</a><div class="navright">{nav}<div class="lang" aria-label="Language / Idioma"><button type="button" id="en" lang="en" aria-pressed="true">EN</button><span aria-hidden="true">/</span><button type="button" id="es" lang="es" aria-pressed="false">ES</button></div></div></nav></header><main id="main" class="wrap">{body}<footer class="foot"><span>© 2026 Carlos Segura</span>{external('https://github.com/carlos-segura-mx/','GitHub ↗')}</footer></main><script src="{prefix}assets/site.js"></script></body></html>'''
def heading(en,es,caption=''):
 return f'<div class="section-title"><h2>{t(en,es)}</h2>{caption}</div>'
def count(n): return t(f'{n} published project'+('s' if n!=1 else ''),f'{n} proyecto'+('s publicados' if n!=1 else ' publicado'))
def card(p,i,prefix):
 title=local(prefix+'work/'+p['slug']+'/index.html',tr(p['title']))
 if p.get('exhibit_html'):
  return f'<article class="case"><div class="number">{i:02}</div><div class="casecopy">{tr(p["category"],"p", " class=\"category\"")}<h3>{title}</h3>{tr(p["description"],"p", " class=\"description\"")}{tr(p["result"],"p", " class=\"finding\"")}<div class="links">{local(prefix+"work/"+p["slug"]+"/index.html",t("View project","Ver proyecto")+" →")}</div></div>{p["exhibit_html"]}</article>'
 thumb=f'<img class="project-thumb" src="{e(src_rel(p["thumbnail"],prefix))}" alt="" loading="lazy">' if p.get('thumbnail') else ''
 return f'<article class="simple-project"><div><h2>{title}</h2>{tr(p["description"],"p")}{local(prefix+"work/"+p["slug"]+"/index.html",t("View project","Ver proyecto")+" →")}</div>{thumb}</article>'
# generated directories only; remove stale unpublished pages from prior build
for dirname in ('collections','work'):
 path=ROOT/dirname
 if path.exists(): shutil.rmtree(path)
 path.mkdir()
rows=[]
for i,cat in enumerate(CATS,1):
 key,en,es,desc_en,desc_es=cat; subset=[p for p in visible if p['collection']==key]
 rows.append(f'<div class="collection-row"><span class="number">{i:02}</span><div><h3>{local("collections/"+key+"/index.html",t(en,es)+" →")}</h3>{t(desc_en,desc_es,"p")}</div><div class="collection-count">{count(len(subset))}</div></div>')
 pre='../../'; breadcrumb=local(pre+'index.html#work',t('Selected work','Proyectos'))+' / '+t(en,es)
 body=f'<section class="collection-head"><p class="breadcrumb">{breadcrumb}</p>{t(en,es,"h1")}{t(desc_en,desc_es,"p")}</section>'
 if subset: body+=heading('Projects','Proyectos',count(len(subset)))+''.join(card(p,j,pre) for j,p in enumerate(subset,1))
 else: body+='<div class="empty">'+t('No published work in this collection yet.','Todavía no hay trabajos publicados en esta colección.','p')+local(pre+'index.html#work',t('Browse other collections','Explorar otras colecciones')+' →')+'</div>'
 path=ROOT/'collections'/key;path.mkdir();(path/'index.html').write_text(layout(en+' | Carlos Segura',es+' | Carlos Segura',body,pre))
for p in visible:
 pre='../../'; cat=C[p['collection']]; bc=local(pre+'index.html#work',t('Work','Proyectos'))+' / '+local(pre+'collections/'+cat[0]+'/index.html',t(cat[1],cat[2]))
 links=''.join(external(l['url'],tr(l['label'])+' ↗') for l in p['links'])
 exhibit=p.get('exhibit_html','')
 body=f'<section class="project-head"><p class="breadcrumb">{bc}</p>{tr(p["title"],"h1")}{tr(p["category"],"p", " class=\"project-meta\"")}{tr(p["description"],"p", " class=\"lede\"")}<div class="links">{links}</div></section><section class="project-body"><div>{t("Result","Resultado","h2")}{tr(p["result"],"p")}{t("Scope and limitations","Alcance y limitaciones","h2")}{tr(p["limitations"],"p")}</div>{exhibit}</section>'
 if p['media']:
  figures=[]
  for m in p['media']:
   src=e(src_rel(m['src'],pre)); cap=tr(m['caption'])
   if m['type']=='image': content=f'<img loading="lazy" src="{src}" alt="{e(m["caption"]["en"])}" data-alt-en="{e(m["caption"]["en"])}" data-alt-es="{e(m["caption"]["es"])}">'
   else:
    poster=f' poster="{e(src_rel(m["poster"],pre))}"' if m.get('poster') else ''
    content=f'<video controls playsinline preload="metadata"{poster} src="{src}"></video>'
   figures.append(f'<figure>{content}<figcaption>{cap}</figcaption></figure>')
  body+='<section class="project-media">'+t('Selected work','Muestras','h2')+'<div class="media-grid">'+''.join(figures)+'</div></section>'
 if p.get('attribution'):
  body+='<section class="project-media">'+t('Source attribution','Créditos de las fuentes','h2')+tr(p['attribution'],'p')+'</section>'
 body+='<p class="project-back">'+local(pre+'collections/'+cat[0]+'/index.html',t('Back to collection','Volver a la colección'))+'</p>'
 path=ROOT/'work'/p['slug'];path.mkdir();(path/'index.html').write_text(layout(p['title']['en']+' | Carlos Segura',p['title']['es']+' | Carlos Segura',body,pre))
intro=(ROOT/'assets/intro.html').read_text(); practice=(ROOT/'assets/practice.html').read_text(); about=(ROOT/'assets/about.html').read_text()
body=intro+'<section id="work">'+heading('Selected work','Proyectos seleccionados',count(len(visible)))+'<div class="collection-list">'+''.join(rows)+'</div></section>'
body+='<section class="collection-section">'+heading('Recent case studies','Casos seleccionados')+''.join(card(p,i,'') for i,p in enumerate([p for p in visible if p['collection']=='analytics'][:4],1))+'</section>'+practice+about
(ROOT/'index.html').write_text(layout('Carlos Segura | Portfolio','Carlos Segura | Portafolio',body))
print(f'Built {len(visible)} published projects, {len(projects)-len(visible)} drafts, {len(CATS)} collections.')
