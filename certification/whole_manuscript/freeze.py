"""Freeze the full manuscript package and its declared local dependencies.

Writes a new content-addressed, read-only snapshot. Originals are not moved,
rewritten, normalized or repaired. Large compiler archives remain separately
byte-bound reproducibility dependencies; model weights are not a premise.
"""
import hashlib
import json
import os
import shutil
import stat
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PARENT = ROOT/'PIE_v2.0/piles/cognition_claim_certification_v0_1'


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024*1024), b''):
            h.update(block)
    return h.hexdigest()


def main():
    frozen = HERE/'frozen'
    if (frozen/'MANIFEST.json').exists():
        raise SystemExit('Snapshot already sealed; do not overwrite it.')
    objects = frozen/'objects'; objects.mkdir(parents=True)
    model = json.loads((PARENT/'MODEL.json').read_text(encoding='utf-8'))
    dependencies = json.loads((PARENT/'MODEL_DEPENDENCIES.json').read_text(encoding='utf-8'))
    working = Path(model['parent']['path']).parent
    publication = working.with_name(working.name.removesuffix('_working_files'))
    selected = {}
    def add(path, role, expected=None):
        path = path.resolve()
        if not path.is_file():
            raise FileNotFoundError(str(path))
        row = selected.setdefault(str(path), {'path': path, 'roles': [], 'prior_sha256': expected})
        if role not in row['roles']: row['roles'].append(role)
    for node in dependencies['nodes']:
        add(Path(node['original_path']), 'declared_dependency:'+node['role'], node['sha256'])
    for directory,role in [(working,'entire_authoring_package'),(publication,'entire_publication_package'),
                            (ROOT/'PIE_v2.0/Fin/pie_runtime','runtime_dependency_package')]:
        for path in directory.rglob('*'):
            if path.is_file() and '__pycache__' not in path.parts:
                add(path,role)
    for name in ['MODEL.json','MODEL_DEPENDENCIES.json','BUILD_RECEIPT.json',
                 'formal/Definitions.lean','formal/Challenge.lean','formal/Main.lean',
                 'formal/Audit.lean','verification_sources/rh_comparator.json',
                 'verification_sources/rh_Audit.lean','verification_sources/SOURCE_MANIFEST.json',
                 'lean_runs/minimal_001/comparator.json','lean_runs/minimal_001/challenge.export',
                 'lean_runs/minimal_001/solution.export',
                 'lean_runs/minimal_001/FORMAL_CERTIFICATION.json',
                 'colosseum/TRIAL_FIELD.json','colosseum/AUTHORITY.json',
                 'colosseum/ACTION_PARAMETERS.json','colosseum/candidate_worker.py',
                 'colosseum/run_trials.py','colosseum/judge_trials.py','colosseum/CURRENT_RUN.json']:
        add(PARENT/name,'prior_candidate_or_trial_apparatus')
    for name in ['PIE_v2.0/Fin/spec/tool_operations_v0_1.json',
                 'PIE_v2.0/tools/run_pie_universal_translation_v0_1.py',
                 'PIE_v2.0/tools/pie_language_index_v0_1.py',
                 'tools/run_cross_lane_hessian_upgrade_v0_1.py',
                 'lit/remark.pdf','instructions/TRANSLATION_CORRECTION_LEDGER_v0_1.md']:
        add(ROOT/name,'certification_or_grammar_dependency')
    # Capture scholarly source files available locally, not external URL text
    # inferred from citation titles. Each cited URL remains a bibliographic
    # reference unless its actual local content is in this manifest.
    for name in ['lit/the-music-of-the-primes.pdf','lit/zeta-paper_v2.pdf',
                 'lit/2015.74738.Longinus-On-The-Sublime.pdf','lit/Paradise_Lost.pdf']:
        if (ROOT/name).is_file(): add(ROOT/name,'available_local_literature')
    rows = []
    for key,selected_row in sorted(selected.items()):
        source = selected_row['path']; digest = sha(source)
        target = objects/(digest+source.suffix)
        if not target.exists():
            shutil.copyfile(source,target)
            if sha(target)!=digest: raise ValueError('snapshot copy changed: '+key)
            target.chmod(stat.S_IREAD)
        rows.append({'original_path':key,'sha256':digest,'bytes':source.stat().st_size,
                     'snapshot':str(target),'roles':selected_row['roles'],
                     'matches_prior_binding':selected_row['prior_sha256'] in (None,digest)})
    binaries = PARENT/'_tooling/lean-4.36.0-windows/bin'
    toolchain = [{'path':str(binaries/name),'sha256':sha(binaries/name)}
                for name in ['lake.exe','lean.exe','leanexport.exe','leanchecker.exe',
                             'leanchecker-paranoid.exe','nanoda_bin.exe']]
    policy={'repair_candidate':False,'weaken_claims':False,'weaken_trials':False,
            'replace_candidate_with_passing_control':False,
            'allow_formalization_and_test_apparatus_only':True,
            'stopping_condition':'Record the actual verdict and formalization obstructions, then stop.'}
    manifest={'schema':'whole-manuscript-frozen-source-closure-v0.1',
              'manuscript_version':'dichotomy_of_a_multifaceted_holonomy_v0_13',
              'working_root':str(working),'publication_root':str(publication),
              'policy':policy,'files':rows,'compiler_and_kernel_dependencies':toolchain,
              'prior_declared_dependency_nodes':len(dependencies['nodes']),
              'claim_records':len(model['claims']),'model_groups':len(model['model_groups']),
              'dependency_boundary':'Complete authoring/publication directories, every declared model dependency, runtime package and exact trial/certification inputs. External scholarly URLs are retained as references; unfetched external contents are not invented.',
              'source_changes_during_freeze':[]}
    for row in rows:
        if sha(Path(row['original_path']))!=row['sha256']:
            manifest['source_changes_during_freeze'].append(row['original_path'])
    out=frozen/'MANIFEST.json'; out.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    out.chmod(stat.S_IREAD)
    seal={'schema':'whole-manuscript-freeze-seal-v0.1','manifest':{'path':str(out),'sha256':sha(out)},
          'file_bindings':len(rows),'unique_objects':len(list(objects.iterdir())),
          'source_changes':manifest['source_changes_during_freeze'],
          'prior_binding_mismatches':[row['original_path'] for row in rows if not row['matches_prior_binding']],
          'policy':policy}
    (HERE/'FREEZE_SEAL.json').write_text(json.dumps(seal,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(seal,ensure_ascii=False))


if __name__=='__main__':main()
