"""Run from the project folder: python -m pip install httpx; python tests/backend.py"""
import os, sys, tempfile, io, base64
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
os.environ['MATHS_STUDIO_DATA']=tempfile.mkdtemp()
from fastapi.testclient import TestClient
from main import app, ROOT
from pptx import Presentation
import fitz
c=TestClient(app)
assert c.get('/').status_code==200
for eq in [r'\frac{1}{2}(a+b)h',r'x^2+3x-4',r'\sqrt{49}',r'\pi r^2']:
    assert c.post('/api/equation',json={'latex':eq}).status_code==200
assert c.post('/api/equation',json={'latex':r'\badcommand'}).status_code==400
assert c.put('/api/projects/test',json={'title':'Test','slides':[{'type':'ido','blocks':[]}]}).status_code==200
assert c.get('/api/projects/test').json()['title']=='Test'
assert c.get('/api/projects').json()[0]['count']==1
raw=(ROOT/'static/templates/ido.png').read_bytes(); data='data:image/png;base64,'+base64.b64encode(raw).decode()
for kind in ['pptx','pdf']:
    r=c.post('/api/export/'+kind,json={'title':'Test','images':[data,data],'notes':['Teacher note','']});assert r.status_code==200,r.text
    if kind=='pptx':
        p=Presentation(io.BytesIO(r.content));assert len(p.slides)==2;assert 'Teacher note' in p.slides[0].notes_slide.notes_text_frame.text
    else:
        with fitz.open(stream=r.content,filetype='pdf') as d: assert len(d)==2
assert c.post('/api/template',files={'file':('blank.png',raw,'image/png')},data={'page':1,'mode':'slide'}).status_code==200
print('PASS: equation rendering, saving/loading, PNG template import, PDF and PowerPoint export')
