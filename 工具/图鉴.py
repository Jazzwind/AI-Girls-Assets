from pathlib import Path
import os,hashlib,csv,html,json
from PIL import Image
os.chdir(Path(__file__).resolve().parents[1])
sources={i['file']:i for i in json.loads(Path('下载来源.json').read_text('utf-8-sig'))}
links=[
('原设','ZipZipPipe · 角色原画','https://www.bilibili.com/opus/1233069202138464289'),
('原设','ZipZipPipe · 角色三视图','https://www.bilibili.com/opus/1238613841710940181'),
('角色','白龙娘设定与衍生版本索引','https://github.com/HABAI182/ai-girls-atlas/blob/main/characters/gpt/README.md'),
('图集','tenghuan123 · Q 版图集提交','https://github.com/legeling/awesome-codex-pet/issues/246'),
('图集','Q 版使用说明 · 仅限非商业使用','https://github.com/legeling/awesome-codex-pet/blob/022aea52f75841d31f57b7596479ebb425480a50/pets/gpt-dragon-girl--tenghuan123/submission.json'),
('图集','Q 版原始图集 PNG','https://raw.githubusercontent.com/tenghuan123/awesome-codex-pet/90db011377e9b0fcc9d62fbed9740a2895e850b8/pet-previews/gpt-dragon-girl--tenghuan123/contact-sheet.png'),
('图集','tenghuan123 · Codex Pet 作品页','https://codexpet.top/contributors/tenghuan123'),
('图集','legeling · GPT Dragon Girl 版本记录','https://github.com/legeling/awesome-codex-pet/blob/022aea52f75841d31f57b7596479ebb425480a50/pets/gpt-dragon-girl--legeling/submission.json'),
('参考','B 站 · 当我告诉 ChatGPT，今天必须有一个 AI 离开这个家之后……','https://www.bilibili.com/video/BV1rt25zVEmT/'),
('参考','SeaArt · GPT 龙娘模型资料（未使用）','https://www.seaart.ai/models/detail/b9c266b2f5cb150b1c80f3c0d34bc109'),
('参考','SeaArt · 龙娘模型转载页（未使用）','https://www.seaart.ai/zhCN/models/detail/769e89935f98823b69c35e7a43b11440'),
('项目','退订求生欲测试 · 视频工程','https://github.com/Jazzwind/AI-Subscription-Survival-Test')]
for a in sources.values():
    if a['file'].endswith('.mp4'):a['page']=links[8][2];a['url']=None
    if a['file']=='contact-sheet.png':a['page']=links[3][2]
    if a['url'] and not any(l[2]==a['url'] for l in links):links.append(('图片',a['file'],a['url']))
out=Path('05 网页与出处');out.mkdir(exist_ok=True)
(out/'来源导航.md').write_text('# 来源导航\n\n链接来自下载记录及本项目检索。未下载的外站页面只保存导航，非授权声明。\n\n'+'\n'.join('- '+g+' · ['+n+']('+url+')' for g,n,url in links),'utf8')
records=[];cards=[]
def filehash(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for p in sorted(Path('.').glob('0[1-4] */**/*')):
    if not p.is_file():continue
    dims='';alpha=False
    if p.suffix.lower() in ['.jpg','.png','.webp','.jpeg']:
        with Image.open(p) as im:
            dims='%d × %d'%im.size;alpha='A' in im.getbands()
    info=sources.get(p.name,{})
    group=p.parts[0][3:]
    records.append([p.as_posix(),group,p.stat().st_size,dims,info.get('page') or '',info.get('url') or '',filehash(p)])
    if not dims or group=='使用案例':continue
    name={'表情A':'表情 A · 微笑、挥手、挽留、大笑','表情B':'表情 B · 思考、吃惊、对账、摊手','白龙娘封面':'白龙娘 · 手机封面','挥手零钱包':'白龙娘 · 挥手与零钱包','contact-sheet':'Q 版精灵图 · 非商用'}.get(p.stem,p.stem)
    src=p.as_posix()
    refs=''.join(f'<a href="{u}" target="_blank" rel="noreferrer">{n}</a>' for n,u in [('来源',info.get('page')),('原始链接',info.get('url'))] if u and not (n=='原始链接' and u==info.get('page')))
    tags=' '.join([group,name,p.parts[1],p.name,'GPT 龙娘 白龙娘' if 'GPT' in src or 'ChatGPT' in src else '', '透明' if alpha else ''])
    cards.append((group=='生成图',f'<article data-tags="{html.escape(tags)}"><a href="{src}" target="_blank"><img alt="{name}" loading="lazy" src="{src}"></a><section><small>{group}　{dims}　{p.suffix[1:].upper()}</small><h3>{name}</h3><a href="{src}" download>保存原件</a> {refs}</section></article>'))
with open(out/'素材清单.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['路径','分类','字节','尺寸','来源页','原始链接','SHA256']);w.writerows(records)
page="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AI 娘素材库</title>
<style>*{box-sizing:border-box}body{background:#100f1d;color:#f8f6ff;margin:auto;max-width:1440px;padding:32px 4%;font:16px/1.6 'Microsoft YaHei',sans-serif}header{display:flex;align-items:center;justify-content:space-between;background:radial-gradient(ellipse at 85% 90%,#7556bb,#30254b 43%,#211d37 77%);border-radius:24px;padding:0 5%;margin-bottom:22px}header img{height:234px;max-width:36%;object-fit:contain}h1{margin:0;font-size:clamp(30px,5vw,60px);letter-spacing:1px}a{color:#b8f9e1;text-decoration:none;margin-right:12px}a:hover{text-decoration:underline}small{color:#b9afda}input,button{font:inherit;color:#eeeaff;background:#25203e;border:1px solid #48405e;padding:7px 14px;margin:4px;border-radius:14px}button{cursor:pointer}button.active,button:hover{color:#100f20;background:#cabaff}input{max-width:95%}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(265px,100%),1fr));gap:18px;margin:20px 0}article{background:#211e35;border-radius:17px;overflow:hidden}article>a{margin:0;display:block;background:linear-gradient(145deg,#50456c,#282443)}article img{width:100%;height:278px;object-fit:contain;display:block}section{padding:14px}h3{font-size:16px;margin:4px 0 12px}section a{font-size:14px}li{padding:5px 0}nav{padding-bottom:6px}#sources{overflow-wrap:anywhere} @media(max-width:600px){header img{height:160px}header small{display:none}body{padding-top:12px}}</style>
<header><div><small>JAZZWIND　 /　 CHARACTER ARCHIVE</small><h1>AI 娘素材库</h1><nav><a href="#works">使用案例</a><a href="#sources">出处与链接</a><a href="05 网页与出处/素材清单.csv">清单</a></nav></div><img src="02 生成图/ChatGPT/挥手零钱包.png" alt="白龙娘"></header>
<input type=search id=q placeholder="搜索角色、表情、文件名" aria-label="素材搜索"><span id=buttons></span> <small id=count></small><main>"""
page+=''.join(x[1] for x in sorted(cards,key=lambda x:not x[0]))
page+='</main><h2 id="works">使用案例</h2>'
for p in sorted(Path('04 使用案例').glob('*/发布助手.html')):
    page+=f'<a href="{p.as_posix()}" target="_blank">{p.parent.name} ↗</a>'
page+='<a href="https://www.bilibili.com/video/BV1rt25zVEmT/" target="_blank">B 站参考原片 ↗</a>'
page+='<h2 id="sources">出处与链接</h2><p>图集作者标注仅限非商业使用。下载和收录不代表获得公开分发或商业授权。</p><ul>'
page+=''.join(f'<li><small>{g}</small>　<a href="{u}" rel="noreferrer" target="_blank">{n}</a></li>' for g,n,u in links)
page+=r"""</ul><script>
const q=document.querySelector('#q'),list=[...document.querySelectorAll('article')];let filter='';
function refresh(){let n=0;for(const a of list){let s=a.dataset.tags.toLowerCase();a.hidden=![filter,...q.value.trim().split(/\s+/)].every(t=>s.includes(t.toLowerCase()));if(!a.hidden)n++}document.getElementById('count').textContent=n+' / '+list.length;document.querySelectorAll('button').forEach(b=>b.classList.toggle('active',b.value===filter))}
for(const k of ['','生成图','下载原图','透明','ChatGPT','Claude','Codex','Gemini','Grok','Kimi','Image 2']){let b=document.createElement('button');b.value=k;b.textContent=k||'全部';b.onclick=()=>{filter=k;refresh()};document.getElementById('buttons').append(b)}q.oninput=refresh;refresh()</script></html>"""
Path('index.html').write_text(page,'utf8')
print(len(records),len(cards),len(links))

