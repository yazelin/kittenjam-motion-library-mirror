"""抓原站並改寫成可以放在 GitHub Pages 子目錄的快取：python3 build.py（輸出到 site/）"""
import json, pathlib, re, shutil, subprocess

ORIGIN = 'https://motion.kittenjam.com'
SITE = pathlib.Path('site')
# JS 動態載入、wget -p 掃不到的檔案；原站新增時補在這裡
EXTRA = ['popularity.json', 'img/sheep-run1.webp', 'img/sheep-run2.webp',
         'guide/kitten.webp', 'guide/kitten-present.webp']

# wget 只要有一個引用 404 就回非零，成敗改由下面的檢查判斷
subprocess.run(['wget', '-q', '-p', '-nH', '-P', str(SITE), '-e', 'robots=off',
                ORIGIN + '/', ORIGIN + '/og.png', *(f'{ORIGIN}/{p}' for p in EXTRA)])
for name in ['index.html', 'app.js', 'data.js', 'fx.js', 'fx.css', 'i18n.js']:
    assert (SITE / name).stat().st_size, f'沒抓到 {name}'

# 帶 ?v=2 的檔案存成不帶查詢字串的名字
for f in list(SITE.rglob('*\\?*')) + list(SITE.rglob('*?*')):
    if f.is_file() and '?' in f.name:
        f.replace(f.with_name(f.name.split('?')[0]))


def edit(name, old, new):
    p = SITE / name
    s = p.read_text(encoding='utf-8')
    assert old in s, f'{name} 找不到要改寫的字串：{old}（原站可能又改版了）'
    p.write_text(s.replace(old, new), encoding='utf-8')


def local_or_origin(m):
    attr, path = m[1], m[2]
    file = path.split('?')[0].split('#')[0]
    if file == '':
        return f'{attr}="./{path}"'
    if (SITE / file).is_file():
        return f'{attr}="{file}"'
    return f'{attr}="{ORIGIN}/{path}"'


index = SITE / 'index.html'
html = index.read_text(encoding='utf-8')
html = re.sub(r'<script[^>]*src="/_vercel/[^"]*"[^>]*></script>', '', html)
html = re.sub(r'\b(src|srcset|href)="/(?!/)([^"]*)"', local_or_origin, html)
index.write_text(html, encoding='utf-8')

# 快取站不送原作者的流量統計
(SITE / 'tracking.js').write_text('window.gcEvent=function(){};\n', encoding='utf-8')
edit('app.js', "'/popularity.json'", "'popularity.json'")
edit('app.js', '${LP}/fx/', ORIGIN + '${LP}/fx/')       # 單一效果頁沒有快取，連回原站
edit('fx.js', '"/img/', '"img/')
app = (SITE / 'app.js').read_text(encoding='utf-8')
app = re.sub(r"href:'/(?!/)", f"href:'{ORIGIN}/", app)    # 吉祥物泡泡裡的站內連結
(SITE / 'app.js').write_text(app, encoding='utf-8')

s = (SITE / 'data.js').read_text(encoding='utf-8')
i = s.index('const ITEMS=') + len('const ITEMS=')
items = json.loads(s[i:s.index('];', i) + 1])
assert len(items) >= 300, f'效果只剩 {len(items)} 個'
tail = '\n配色：請依照網站既有的主題色與風格自行搭配，不要另外指定顏色。'
for it in items:
    it['copy_prompt'] = f"「{it['zh']}（{it['en']}）」動態效果：{it['prompt']}{tail}"
(SITE / 'effects.json').write_text(json.dumps(items, ensure_ascii=False, indent=0), encoding='utf-8')
shutil.copy('llms.txt', SITE)
print(f'{len(items)} 個效果')
