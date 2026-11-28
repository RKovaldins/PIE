from pathlib import Path
import hashlib
import json
import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parent
SOURCES=ROOT/'verification_sources';SOURCES.mkdir(exist_ok=True)
TOOLS=ROOT/'_tooling';TOOLS.mkdir(exist_ok=True)
(TOOLS/'.gitignore').write_text('*\n',encoding='utf-8')
headers={'User-Agent':'PIE-source-bound-certification-experiment','Accept':'application/vnd.github+json'}
def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=60) as r:
        return r.read()

urls={
 'rh_comparator.json':'https://math.mit.edu/~drew/grh/comparator.json',
 'rh_Audit.lean':'https://math.mit.edu/~drew/grh/Audit.lean',
 'rh_verification_page.html':'https://math.mit.edu/~drew/grh/',
 'lake_checker_help.lean':'https://raw.githubusercontent.com/leanprover/lean4/v4.36.0/src/lake/Lake/CLI/Help.lean',
}
manifest=[]
for name,url in urls.items():
    data=fetch(url);p=SOURCES/name;p.write_bytes(data)
    manifest.append({'url':url,'path':str(p),'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)})
    print('source',name,len(data),flush=True)

release_url='https://api.github.com/repos/leanprover/lean4/releases/tags/v4.36.0'
release=json.loads(fetch(release_url))
(SOURCES/'lean_release.json').write_text(json.dumps(release,indent=2)+'\n',encoding='utf-8')
asset=next(x for x in release['assets'] if x['name']=='lean-4.36.0-windows.zip')
archive=TOOLS/asset['name']
if not archive.exists() or archive.stat().st_size!=asset['size']:
    start=time.monotonic();last=0;total=0
    with urllib.request.urlopen(urllib.request.Request(asset['browser_download_url'],headers=headers),timeout=90) as response, archive.open('wb') as stream:
        while True:
            chunk=response.read(4*1024*1024)
            if not chunk:break
            stream.write(chunk);total+=len(chunk)
            if total-last>=64*1024*1024:
                last=total;print('download_bytes',total,'of',asset['size'],'elapsed_s',round(time.monotonic()-start),flush=True)
    assert total==asset['size'],(total,asset['size'])
h=hashlib.sha256()
with archive.open('rb') as stream:
    for chunk in iter(lambda:stream.read(8*1024*1024),b''):h.update(chunk)
digest=h.hexdigest()
if asset.get('digest'):assert asset['digest']=='sha256:'+digest
manifest.append({'url':asset['browser_download_url'],'path':str(archive),'bytes':archive.stat().st_size,'sha256':digest,'release_asset_digest':asset.get('digest'),'role':'same v4.36.0 release used for the independent RH Comparator judgement'})
(SOURCES/'SOURCE_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
print('DOWNLOAD_COMPLETE',str(archive),digest,flush=True)
