from pathlib import Path
import json, os, re, shutil, unicodedata
from html import escape
from datetime import datetime, timezone, timedelta
import mistune, bleach
R=Path(__file__).resolve().parent; D=R/'dist'
C=['Chính trị','Thời sự','Thế giới','Kinh tế','Đời sống','Sức khỏe','Giới trẻ','Giáo dục','Du lịch','Văn hóa','Giải trí','Thể thao','Công nghệ','Xe','Video','Tiêu dùng','Thời trang trẻ']
NAME='Thanh Niên Đổi Mới'; TZ=timezone(timedelta(hours=7))
def e(x): return escape(str(x),quote=True)
def slug(x):
    x=unicodedata.normalize('NFD',str(x).lower().replace('đ','d')); return re.sub(r'[^a-z0-9]+','-', ''.join(c for c in x if not unicodedata.combining(c))).strip('-')
def dt(x): return datetime.fromisoformat(str(x).replace('Z','+00:00')).astimezone(TZ)
def url(a): return '/bai/'+a['id']+'/'
def caturl(c): return '/chuyen-muc/'+slug(c)+'/'
def photo(a):
    x=str(a.get('image','')); return x if re.fullmatch(r'/assets/uploads/[^\s<>"\\]+',x) and '..' not in x else ''
def image(a):
    x=photo(a); return f'<a class="img" href="{url(a)}" aria-label="{e(a["title"])}">'+(f'<img src="{e(x)}" alt="{e(a.get("caption") or a["title"])}" loading="lazy">' if x else f'<span style="display:flex;align-items:center;justify-content:center;height:100%;min-height:65px;width:100%;background:linear-gradient(135deg,#e6f3fb,#c2dfef);color:#236188;text-align:center;font:600 14px/1.5 Arial,sans-serif">{e(a["category"])}</span>')+'</a>'
def sample_badge(a): return '<small style="display:block;font:600 11px/1.4 Arial,sans-serif;color:var(--mute);margin-top:4px">Bài mẫu</small>' if a['id'].startswith('demo-') else ''
def heading(a,tag='h3'): return f'<{tag}><a href="{url(a)}">{e(a["title"])}</a>{sample_badge(a)}</{tag}>'
def card(a): return f'<article>{image(a)}<div>{heading(a)}<p class="note">{e(a["category"])}</p></div></article>'
def mini(a): return f'<article class="mini">{image(a)}{heading(a)}</article>'
def listitems(xs): return ''.join(f'<li><a href="{url(a)}">{e(a["title"])}{sample_badge(a)}<span class="time">{dt(a["date"]).strftime("%H:%M · %d/%m/%Y")}</span></a></li>' for a in xs)
def links(active=''): return ''.join(f'<a href="{caturl(c)}"'+(' class="on"' if c==active else '')+f'>{e(c)}</a>' for c in C)
def empty(t='Chưa có bài viết.'): return f'<div class="empty"><h2>{e(t)}</h2><p>Nội dung sẽ xuất hiện sau khi được biên tập và xuất bản.</p></div>'
def layout(title,body,desc='',active='',ogimage='',article=None):
    site=os.environ.get('URL','').rstrip('/'); canonical=(site+url(article)) if article and site else ''
    meta=(f'<link rel="canonical" href="{e(canonical)}"><meta property="og:url" content="{e(canonical)}">' if canonical else '')
    if ogimage and site: meta+=f'<meta property="og:image" content="{e(site+ogimage)}">'
    if article and article['id'].startswith('demo-'): meta+='<meta name="robots" content="noindex, nofollow"><style>.abody p:last-child{font-size:12px;color:var(--mute);line-height:1.6}</style>'
    return f'''<!doctype html><html lang="vi" data-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="{'article' if article else 'website'}">{meta}<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Noto+Serif:wght@600;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/site.css"></head><body>
    <div class="top"><div class="wrap"><nav><span id="today"></span><span>Trang thông tin</span></nav><div class="soc">{NAME}</div></div></div>
    <header class="mast"><div class="wrap"><a class="logo image-logo" href="/" aria-label="Trang chủ"><img src="/assets/logo.webp" alt="Thanh Niên Đổi Mới Online"></a><div class="mast-banner"><img src="/assets/chao-mung-dai-hoi-doan.webp" alt="Nhiệt liệt chào mừng Đại hội đại biểu Đoàn TNCS Hồ Chí Minh – Đoàn kết – Bản lĩnh – Sáng tạo – Phát triển" width="2048" height="682"></div><div class="tools"><form class="search" id="sf" role="search"><input id="q" placeholder="Tìm kiếm" aria-label="Tìm kiếm" required><button aria-label="Tìm">⌕</button></form><button id="theme-switch" class="theme-switch" aria-label="Chuyển giao diện">☾</button></div></div><div class="quick"><div class="wrap"><a href="/">Tin mới</a><a href="{caturl('Kinh tế')}">Tin thị trường</a><a href="{caturl('Giới trẻ')}">Giới trẻ</a><a href="{caturl('Video')}">Multimedia</a></div></div></header>
    <nav class="nav" aria-label="Chuyên mục"><div class="wrap"><a class="home {'on' if not active else ''}" href="/" aria-label="Trang chủ">⌂</a>{links(active)}</div></nav>{body}
    <footer><div class="wrap"><div class="fcats">{links()}</div><div class="finfo"><div class="logo image-logo footer-logo"><img src="/assets/logo.webp" alt="{NAME}"></div><div><p>© {NAME}</p><p>Thông tin đơn vị vận hành sẽ được cập nhật.</p></div></div></div></footer><button class="totop" id="totop" aria-label="Lên đầu trang">↑</button><dialog class="search-dialog" id="search-dialog"><header><h2>Kết quả tìm kiếm</h2><button id="close-search">Đóng ×</button></header><div id="results"></div></dialog><script src="/assets/site.js" defer></script></body></html>'''
def write(path,html):
    p=D/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(html,encoding='utf-8')
if D.exists(): shutil.rmtree(D)
D.mkdir(); shutil.copytree(R/'assets',D/'assets'); shutil.copytree(R/'admin',D/'admin')
repo=os.environ.get('CMS_REPO',''); repo_url=os.environ.get('REPOSITORY_URL',''); match=re.search(r'github\.com[:/]([^/]+/[^/]+?)(?:\.git)?/?$',repo_url)
if not repo and match: repo=match.group(1)
if not re.fullmatch(r'[\w.-]+/[\w.-]+',repo):
    if os.environ.get('NETLIFY')=='true': raise SystemExit('Set CMS_REPO to GitHub owner/repo in Netlify environment variables.')
    repo='YOUR_GITHUB_USERNAME/YOUR_REPOSITORY'
branch=os.environ.get('CMS_BRANCH','main')
config={'backend':{'name':'github','repo':repo,'branch':branch},'locale':'vi','media_folder':'assets/uploads','public_folder':'/assets/uploads','publish_mode':'editorial_workflow','collections':[{'name':'posts','label':'Bài viết','label_singular':'Bài viết','folder':'content/posts','create':True,'delete':True,'extension':'json','format':'json','slug':'{{slug}}','summary':'{{title}} · {{category}}','fields':[{'label':'Tiêu đề','name':'title','widget':'string'},{'label':'Chuyên mục','name':'category','widget':'select','options':C},{'label':'Tác giả','name':'author','widget':'string'},{'label':'Ngày đăng','name':'date','widget':'datetime'},{'label':'Mô tả ngắn (sapo)','name':'description','widget':'text'},{'label':'Ảnh đại diện','name':'image','widget':'image','required':False},{'label':'Chú thích / nguồn ảnh','name':'caption','widget':'string','required':False},{'label':'Tin nổi bật','name':'featured','widget':'boolean','default':False},{'label':'Nội dung','name':'body','widget':'markdown'}]}]}
# JSON is valid YAML 1.2 and avoids escaping configuration values incorrectly.
write('admin/config.yml',json.dumps(config,ensure_ascii=False,indent=2))
posts=[]
for f in sorted((R/'content/posts').glob('*.json')):
    a=json.loads(f.read_text(encoding='utf-8')); a['id']=slug(f.stem)
    if not a['id'] or a['category'] not in C: raise ValueError(f'Invalid post: {f}')
    dt(a['date']); posts.append(a)
if len({a['id'] for a in posts})!=len(posts): raise ValueError('Duplicate article slugs')
posts.sort(key=lambda a:dt(a['date']),reverse=True)
featured=sorted(posts,key=lambda a:(not a['id'].startswith('demo-'),bool(a.get('featured'))),reverse=True)
if featured:
    a=featured[0]; hero=f'<section class="hero"><article>{image(a)}<span class="eyebrow">{e(a["category"])} / Tin nổi bật</span>{heading(a,"h1")}<p class="sum">{e(a["description"])}</p></article><div class="stack1"><span class="eyebrow">Đáng chú ý</span>'+''.join(f'<article>{image(b)}{heading(b)}<p class="sum">{e(b["description"])}</p></article>' for b in featured[1:5])+'</div></section>'
else: hero=empty('Chào mừng đến với Thanh Niên Đổi Mới')
blocks=''.join(f'<div class="blk"><h2 class="sec-h"><a href="{caturl(c)}">{e(c)}</a><a class="more" href="{caturl(c)}">Xem thêm ›</a></h2><div class="lead">{image(xs[0])}{heading(xs[0])}</div>'+''.join(mini(a) for a in xs[1:4])+'</div>' for c in C if (xs:=[a for a in posts if a['category']==c]))
main=f'<main class="wrap"><div class="edition"><h2>Trang nhất</h2><small>{NAME}</small></div><div class="grid"><div>{hero}'+(f'<section class="row3">{"".join(card(a) for a in featured[5:8])}</section>' if len(featured)>5 else '')+(f'<section class="focus"><h2>Tiêu điểm</h2><div class="flist">{"".join(mini(a) for a in featured[8:14])}</div></section>' if len(featured)>8 else '')+f'</div><aside><div class="tabs"><div role="tablist"><button aria-selected="true" role="tab">Tin mới</button></div><ol>{listitems(posts[:6])}</ol>'+('<p class="note" style="padding:12px">Chưa có tin mới.</p>' if not posts else '')+'</div><div class="ad">Vị trí quảng cáo</div></aside></div>'+(f'<section class="blocks">{blocks}</section>' if blocks else '')+'</main>'
video=[a for a in posts if a['category']=='Video'];
if video: main+=f'<section class="mm"><div class="wrap"><h2 class="sec-h">Multimedia</h2><div class="mmgrid"><div class="mmbig">{image(video[0])}{heading(video[0])}</div><div class="mmside">{"".join(mini(a) for a in video[1:5])}</div></div></div></section>'
write('index.html',layout(NAME+' – Trang thông tin',main,'Tin tức, thông tin và đời sống.'))
for c in C:
    xs=[a for a in posts if a['category']==c]; body=f'<main class="wrap"><div class="edition"><h2>{e(c)}</h2></div>'+(''.join(f'<section class="row3">{"".join(card(a) for a in xs[i:i+3])}</section>' for i in range(0,len(xs),3)) if xs else empty())+'</main>'; write('chuyen-muc/'+slug(c)+'/index.html',layout(c+' – '+NAME,body,active=c))
md=mistune.create_markdown(escape=True)
for a in posts:
    text=bleach.clean(md(a['body']),tags=['p','h1','h2','h3','h4','h5','h6','strong','em','a','img','ul','ol','li','blockquote','br','hr','code','pre'],attributes={'a':['href','title'],'img':['src','alt','title']},protocols=['http','https','mailto'],strip=True)
    related=[b for b in posts if b['id']!=a['id']]; related.sort(key=lambda b:b['category']!=a['category'])
    cover=f'<figure><img class="article-cover" src="{e(photo(a))}" alt="{e(a.get("caption") or a["title"])}"><figcaption>{e(a.get("caption",""))}</figcaption></figure>' if photo(a) else ''
    body=f'<section id="art" class="wrap"><div class="agrid"><article class="art"><nav class="crumb"><a href="/">Trang chủ</a> › <a href="{caturl(a["category"])}">{e(a["category"])}</a></nav><h1>{e(a["title"])}</h1><div class="ameta"><b>{e(a["author"])}</b><time datetime="{e(a["date"])}">{dt(a["date"]).strftime("%H:%M · %d/%m/%Y")}</time><button id="cp">Sao chép liên kết</button></div><p class="sapo">{e(a["description"])}</p>{cover}<div class="abody">{text}</div><p class="asign">{e(a["author"])}</p><a class="back" href="/">← Về trang chủ</a></article><aside class="aside2"><div class="box"><h2 class="sec-h">Tin liên quan</h2>{"".join(mini(b) for b in related[:5])}</div></aside></div></section>'
    write('bai/'+a['id']+'/index.html',layout(a['title']+' – '+NAME,body,a['description'],a['category'],photo(a),a))
write('search.json',json.dumps([{'title':a['title'],'category':a['category'],'description':a['description'],'url':url(a)} for a in posts],ensure_ascii=False))
write('404.html',layout('Không tìm thấy trang – '+NAME,'<main class="wrap">'+empty('Không tìm thấy trang')+'<a class="back" href="/">Về trang chủ</a></main>'))
print(f'Built {len(posts)} published posts; repo: {repo}')
