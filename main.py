"""Local emmy server. Do not expose this unauthenticated MVP publicly."""
from pathlib import Path
import base64, io, json, os, re, shutil, subprocess, tempfile, uuid, threading
from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from PIL import Image
from pptx import Presentation
from pptx.util import Inches
import fitz
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image

ROOT = Path(__file__).resolve().parent
DATA = Path(os.environ.get('MATHS_STUDIO_DATA', ROOT / 'data'))
DATA.mkdir(parents=True, exist_ok=True)
app = FastAPI(title='emmy')
app.mount('/static', StaticFiles(directory=ROOT / 'static'), name='static')
LOCK = threading.Lock()

@app.get('/')
def home():
    return FileResponse(ROOT / 'static' / 'index.html', headers={'Cache-Control': 'no-store'})

@app.get('/api/version')
def version():
    return {'name': 'emmy', 'version': '0.6'}

def project_path(key):
    if not re.fullmatch(r'[a-zA-Z0-9_-]{1,80}', key): raise HTTPException(400, 'Invalid project ID')
    return DATA / (key + '.json')

@app.get('/api/projects')
def projects():
    items=[]
    for p in DATA.glob('*.json'):
        try:
            d=json.loads(p.read_text()); items.append({'id':p.stem,'title':d['title'],'updated':d.get('updated',''),'count':len(d['slides'])})
        except (ValueError, KeyError, OSError): continue
    return sorted(items,key=lambda x:x['updated'],reverse=True)

@app.get('/api/projects/{key}')
def get_project(key: str):
    p=project_path(key)
    if not p.exists(): raise HTTPException(404,'Lesson not found')
    return json.loads(p.read_text())

@app.put('/api/projects/{key}')
def save_project(key: str, project: dict):
    p=project_path(key)
    if not isinstance(project.get('slides'),list) or not isinstance(project.get('title'),str): raise HTTPException(400,'Invalid lesson')
    project['id']=key; project['updated']=datetime.now(timezone.utc).isoformat()
    raw=json.dumps(project,ensure_ascii=False)
    if len(raw)>80_000_000: raise HTTPException(413,'Lesson too large')
    with LOCK:
        tmp=p.with_suffix('.tmp'); tmp.write_text(raw); tmp.replace(p)
    return {'ok':True}

class Equation(BaseModel):
    latex: str

@app.post('/api/equation')
def equation(req: Equation):
    s=req.latex.strip()
    if not s or len(s)>1500: raise HTTPException(400,'Enter a shorter equation')
    s=s.removeprefix('\\[').removesuffix('\\]').strip().strip('$')
    try:
        b=io.BytesIO()
        with LOCK: math_to_image('$'+s+'$', b, dpi=220, format='png', color='#171923')
        b.seek(0); im=Image.open(b).convert('RGBA'); out=io.BytesIO(); im.save(out,format='PNG')
        return {'src':'data:image/png;base64,'+base64.b64encode(out.getvalue()).decode(),'width':im.width,'height':im.height}
    except Exception as e: raise HTTPException(400, 'Unsupported or invalid LaTeX: '+str(e)[:250])

def image_bytes(data):
    if not isinstance(data,str) or not data.startswith('data:image/png;base64,'): raise HTTPException(400,'Expected a PNG image')
    try:
        raw=base64.b64decode(data.split(',',1)[1],validate=True)
        im=Image.open(io.BytesIO(raw)); im.verify()
        return raw
    except Exception: raise HTTPException(400,'Invalid image')

class Export(BaseModel):
    title: str
    images: list[str]
    notes: list[str] = []

@app.post('/api/export/{kind}')
def export(kind: str, req: Export):
    if kind not in ('pptx','pdf') or not 1<=len(req.images)<=200: raise HTTPException(400,'Unsupported export or slide count')
    out=io.BytesIO()
    if kind=='pptx':
        prs=Presentation(); prs.slide_width=Inches(13.333333); prs.slide_height=Inches(7.5)
        for i,data in enumerate(req.images):
            s=prs.slides.add_slide(prs.slide_layouts[6]); s.shapes.add_picture(io.BytesIO(image_bytes(data)),0,0,prs.slide_width,prs.slide_height)
            if i<len(req.notes) and req.notes[i]: s.notes_slide.notes_text_frame.text=req.notes[i]
        prs.save(out); media='application/vnd.openxmlformats-officedocument.presentationml.presentation'
    else:
        doc=fitz.open()
        for data in req.images:
            page=doc.new_page(width=960,height=540); page.insert_image(page.rect,stream=image_bytes(data))
        out.write(doc.tobytes(deflate=True)); doc.close(); media='application/pdf'
    out.seek(0); name=re.sub(r'[^a-zA-Z0-9 _-]','',req.title).strip()[:80] or 'lesson'
    return StreamingResponse(out,media_type=media,headers={'Content-Disposition':f'attachment; filename="{name}.{kind}"'})

def png_data(im):
    out=io.BytesIO(); im.convert('RGB').save(out,format='PNG'); return 'data:image/png;base64,'+base64.b64encode(out.getvalue()).decode()

def libreoffice():
    return shutil.which('soffice') or shutil.which('libreoffice') or ('/Applications/LibreOffice.app/Contents/MacOS/soffice' if Path('/Applications/LibreOffice.app/Contents/MacOS/soffice').exists() else None)

@app.post('/api/template')
async def template(file: UploadFile=File(...), page: int=Form(1), mode: str=Form('slide')):
    raw=await file.read(40_000_001)
    if len(raw)>40_000_000: raise HTTPException(413,'Template exceeds 40 MB')
    suffix=Path(file.filename or '').suffix.lower()
    try:
        if suffix in ('.png','.jpg','.jpeg','.webp'):
            im=Image.open(io.BytesIO(raw)); im.thumbnail((1920,1080)); return {'src':png_data(im)}
        if suffix=='.pptx':
            lo=libreoffice()
            if not lo: raise HTTPException(400,'Install LibreOffice to import PowerPoint files, or upload a blank slide as PNG/PDF.')
            with tempfile.TemporaryDirectory() as td:
                folder=Path(td); src=folder/'source.pptx'; src.write_bytes(raw)
                if mode=='layout':
                    prs=Presentation(src)
                    if not 1<=page<=len(prs.slide_layouts): raise HTTPException(400,f'Choose layout 1–{len(prs.slide_layouts)}')
                    for sid in list(prs.slides._sldIdLst):
                        prs.part.drop_rel(sid.rId); prs.slides._sldIdLst.remove(sid)
                    slide=prs.slides.add_slide(prs.slide_layouts[page-1])
                    for shape in list(slide.shapes):
                        if shape.is_placeholder: shape._element.getparent().remove(shape._element)
                    prs.save(src); page=1
                subprocess.run([lo,'-env:UserInstallation='+ (folder/'profile').as_uri(),'--headless','--convert-to','pdf','--outdir',td,str(src)],capture_output=True,timeout=60,check=True)
                raw=(folder/'source.pdf').read_bytes()
        elif suffix!='.pdf': raise HTTPException(400,'Use PNG, JPG, PDF or PPTX')
        with fitz.open(stream=raw,filetype='pdf') as doc:
            if not 1<=page<=len(doc): raise HTTPException(400,f'Choose a page from 1 to {len(doc)}')
            p=doc[page-1]; pix=p.get_pixmap(matrix=fitz.Matrix(1600/p.rect.width,1600/p.rect.width),alpha=False)
            return {'src':'data:image/png;base64,'+base64.b64encode(pix.tobytes('png')).decode()}
    except HTTPException: raise
    except Exception as e: raise HTTPException(400,'Could not import template: '+str(e)[:200])
