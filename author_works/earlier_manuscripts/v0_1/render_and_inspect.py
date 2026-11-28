"""Render every page and prepare contact sheets for visual inspection."""
import json,subprocess
from pathlib import Path
import pdfplumber
from PIL import Image,ImageDraw
HERE=Path(__file__).resolve().parent
def main():
    qa=HERE/'qa';qa.mkdir(exist_ok=True)
    r=subprocess.run(['pdftoppm','-r','85','-png',str(HERE/'manuscript.pdf'),str(qa/'page')],capture_output=True,text=True,timeout=180)
    assert r.returncode==0,r.stderr
    images=sorted(qa.glob('page-*.png'))
    doc=pdfplumber.open(HERE/'manuscript.pdf')
    assert len(images)==len(doc.pages)
    warnings=[]
    for i,page in enumerate(doc.pages):
        for word in page.extract_words():
            x0,y0,x1,y1=word['x0'],word['top'],word['x1'],word['bottom']
            if x0<16 or x1>page.width-16 or y0<12 or y1>page.height-12:
                warnings.append({'page':i+1,'bbox':[x0,y0,x1,y1],'text':word['text']})
    contacts=[]
    for start in range(0,len(images),4):
        thumb_w=640;thumb_h=935;sheet=Image.new('RGB',(thumb_w*2,thumb_h*2),'#b5bdc3');draw=ImageDraw.Draw(sheet)
        for j,p in enumerate(images[start:start+4]):
            im=Image.open(p).convert('RGB');im.thumbnail((thumb_w-18,thumb_h-35))
            x=(j%2)*thumb_w+9;y=(j//2)*thumb_h+24
            sheet.paste(im,(x,y));draw.text((x,y-18),f'Page {start+j+1}',fill='black')
        out=qa/f'contact-{start//4+1:02d}.png';sheet.save(out);contacts.append(str(out))
    report={'pages_rendered':len(images),'page_edge_warnings':warnings,'contacts':contacts,'visual_inspection':'PENDING_HUMAN_OR_MODEL_IMAGE_REVIEW'}
    (HERE/'RENDER_CHECK.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report))
if __name__=='__main__':main()
