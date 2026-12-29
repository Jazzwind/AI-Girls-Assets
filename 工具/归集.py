from pathlib import Path
from hashlib import sha256
from shutil import copy2
import os,csv,json
os.chdir(Path(__file__).resolve().parents[1])
project=Path('../AI-退订求生欲测试')
def digest(p):
    return sha256(p.read_bytes()).hexdigest()
def save(src,out):
    out=Path(out)
    out.parent.mkdir(parents=True,exist_ok=True)
    if not out.exists():copy2(src,out)
    if digest(src)!=digest(out):raise ValueError('Existing file differs: '+str(out))
source=project/'素材/AI娘素材库'
matches={'ChatGPT龙娘':'ChatGPT','GPT娘':'ChatGPT','contact-sheet':'ChatGPT','Claude娘':'Claude','Codex娘':'Codex','Gemini猫':'Gemini','Grok娘':'Grok','Image 2娘':'Image 2','Kimi娘':'Kimi','GPT娘+codex娘':'组合设定','大肥鱼':'大肥鱼'}
for a in source.iterdir():
    dest=Path('03 参考视频') if a.suffix=='.mp4' else Path('01 下载原图')/matches[a.stem]
    save(a,dest/a.name)
for edition in ['白龙娘高清版','白龙娘版','手机聊天版']:
    base=project/edition
    for img in (base/'素材').glob('*.png'):
        save(img,Path('02 生成图/ChatGPT')/img.name)
    for media in base.rglob('*'):
        p=media.relative_to(base)
        if not media.is_file() or p.parts[0] in ('制作','素材'):continue
        if media.suffix in ('.html','.jpg','.png','.mp4','.txt'):save(media,Path('04 使用案例')/edition/p)
save(project/'核验/AI娘素材库-原始清单.csv','05 网页与出处/原始清单.csv')
for name in ['素材/AI娘素材库-原始归档.zip','白龙娘高清版/白龙娘-高清透明素材.zip']:
    save(project/name,Path('本地归档')/Path(name).name)
print('All copied files match their source checksums')

