"""Retrieve the pinned standard mathematical library for proof translation."""
import json
import os
import subprocess
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
MATHLIB=ROOT/'.formal/mathlib-v4.36.0'
BIN=ROOT/'PIE_v2.0/piles/cognition_claim_certification_v0_1/_tooling/lean-4.36.0-windows/bin'
environment=os.environ.copy()
environment['PATH']=str(BIN)+os.pathsep+'C:/Program Files/Git/usr/bin'+os.pathsep+environment.get('PATH','')
environment['MATHLIB_CACHE_DIR']=str(ROOT/'.formal/mathlib-cache')
environment['GIT_CONFIG_COUNT']='1'
environment['GIT_CONFIG_KEY_0']='core.longpaths'
environment['GIT_CONFIG_VALUE_0']='true'
args=[str(BIN/'lake.exe'),'exe','cache','get','Mathlib.Tactic',
      'Mathlib.LinearAlgebra.Matrix.Rank', 'Mathlib.Topology.MetricSpace.Contracting',
      'Mathlib.Topology.Compactness.Compact', 'Mathlib.Analysis.Calculus.FDeriv.Mul',
      'Mathlib.LinearAlgebra.Dimension.Finrank', 'Mathlib.LinearAlgebra.Dual.Defs']
with (HERE/'MATHLIB_BOOTSTRAP.stdout').open('wb') as out,(HERE/'MATHLIB_BOOTSTRAP.stderr').open('wb') as err:
    result=subprocess.run(args,cwd=MATHLIB,env=environment,stdout=out,stderr=err,timeout=1800)
(HERE/'MATHLIB_BOOTSTRAP.json').write_text(json.dumps({'argv':args,'cwd':str(MATHLIB),'exit':result.returncode,
 'source_revision':'fc4f59e577feb1a4956671bc04ac18aaaf8cd842',
 'stdout':str(HERE/'MATHLIB_BOOTSTRAP.stdout'),'stderr':str(HERE/'MATHLIB_BOOTSTRAP.stderr')},indent=2)+'\n')
print('Mathlib bootstrap exit',result.returncode)
if result.returncode:print((HERE/'MATHLIB_BOOTSTRAP.stderr').read_text(encoding='utf-8')[-5000:])
raise SystemExit(result.returncode)
