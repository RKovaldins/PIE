"""Unpack supplied dependencies into an owned local directory."""
import argparse,hashlib,json,os,shutil,sys,zipfile
from pathlib import Path
PUB=Path(__file__).resolve().parents[1]
def unpack(source,dest):
 dest=dest.resolve();dest.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(source)as z:
  for item in z.infolist():
   target=(dest/item.filename).resolve()
   if not target.is_relative_to(dest):raise ValueError('archive path escapes destination')
  z.extractall(dest)
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--python',action='store_true');p.add_argument('--lean',action='store_true');p.add_argument('--mathlib',action='store_true');a=p.parse_args()
 if a.python:
  if sys.version_info[:2]!=(3,12) or os.name!='nt':raise ValueError('Bundled numerical binaries target Windows x64 CPython 3.12; use requirements.txt on other systems.')
  unpack(PUB/'dependencies/python/python312-windows-packages.zip',PUB/'reproduce/vendor')
  print('Python dependencies unpacked; replay.py loads reproduce/vendor automatically.')
 if a.lean:
  unpack(PUB/'dependencies/lean/lean-4.36.0-windows.zip',PUB/'local_tooling')
  print('Lean bin:',PUB/'local_tooling/lean-4.36.0-windows/bin')
 if a.mathlib:
  unpack(PUB/'dependencies/mathlib/mathlib-v4.36.0-source.zip',PUB/'local_tooling')
  dest=PUB/'local_tooling/mathlib-v4.36.0/.lake/packages'
  for archive in (PUB/'dependencies/mathlib/packages').glob('*.zip'):unpack(archive,dest)
  print('Mathlib source:',PUB/'local_tooling/mathlib-v4.36.0')
if __name__=='__main__':main()
