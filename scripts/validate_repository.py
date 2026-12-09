#!/usr/bin/env python3
"""Offline structural validator for the roadmap and Agent Skills repository."""
from pathlib import Path
import json, re, sys
ROOT = Path(__file__).resolve().parents[1]
errors=[]; warnings=[]

def read(path):
    try: return path.read_text(encoding='utf-8')
    except Exception as e:
        errors.append(f'{path.relative_to(ROOT)}: cannot read UTF-8: {e}'); return ''

def check_link(base, target, context):
    target=target.split('#',1)[0].split('?',1)[0].strip()
    if not target or re.match(r'^(https?|mailto):', target) or target.startswith('#'):
        return
    p=(base/target).resolve()
    if not (p.exists() or Path(str(p)+'.md').exists()):
        errors.append(f'{context}: broken local link -> {target}')

skill_dirs=sorted(p for p in (ROOT/'skills').iterdir() if p.is_dir() and (p/'SKILL.md').exists())
if len(skill_dirs)<5: errors.append('Expected at least five installable skills')
for sd in skill_dirs:
    skill=sd/'SKILL.md'; body=read(skill); rel=skill.relative_to(ROOT)
    if not body.startswith('---\n'): errors.append(f'{rel}: missing YAML frontmatter at byte 0'); continue
    parts=body.split('---',2)
    if len(parts)<3: errors.append(f'{rel}: malformed frontmatter'); continue
    front=parts[1]; name=re.search(r'^name:\s*([a-z0-9-]+)\s*$',front,re.M)
    desc=re.search(r'^description:\s*(.+)$',front,re.M)
    if not name: errors.append(f'{rel}: required name missing/invalid')
    elif name.group(1)!=sd.name: errors.append(f'{rel}: name does not match directory {sd.name}')
    if not desc:
        errors.append(f'{rel}: one-line description missing')
    else:
        description=desc.group(1).strip()
        if len(description)>=2 and description[0]==description[-1] and description[0] in ('"', "'"):
            description=description[1:-1]
        if len(description)>1024:
            errors.append(f'{rel}: description exceeds 1024 characters')
    if len(body.splitlines())>500: errors.append(f'{rel}: SKILL.md exceeds 500 lines')
    if len(body.split())>5000: warnings.append(f'{rel}: body exceeds recommended 5000-token rough budget')
    for link in re.findall(r'\[[^\]]+\]\(([^)]+)\)',body): check_link(skill.parent,link,str(rel))
    ev=sd/'evals'/'evals.json'
    if not ev.exists(): errors.append(f'{sd.name}: evals/evals.json missing')
    else:
        try:
            data=json.loads(read(ev))
            if data.get('skill_name')!=sd.name: errors.append(f'{ev.relative_to(ROOT)}: skill_name mismatch')
            if not isinstance(data.get('evals'),list) or len(data['evals'])<3: errors.append(f'{ev.relative_to(ROOT)}: require >=3 eval cases')
            ids=set()
            for case in data.get('evals',[]):
                if not isinstance(case.get('id'),int) or case['id'] in ids: errors.append(f'{ev.relative_to(ROOT)}: eval IDs must be unique integers')
                ids.add(case.get('id'))
                if not case.get('prompt') or not case.get('expected_output'): errors.append(f'{ev.relative_to(ROOT)}: eval missing prompt/expected_output')
                if not isinstance(case.get('expectations'), list) or not case['expectations']: errors.append(f'{ev.relative_to(ROOT)}: eval expectations must be a non-empty list')
        except Exception as e: errors.append(f'{ev.relative_to(ROOT)}: invalid JSON: {e}')

for md in ROOT.rglob('*.md'):
    if any(part in {'.git','.agents','.claude'} for part in md.parts): continue
    text=read(md)
    for link in re.findall(r'\[[^\]]+\]\(([^)]+)\)',text): check_link(md.parent,link,str(md.relative_to(ROOT)))

required=['README.md','AGENTS.md','ROADMAP.md','CONTRIBUTING.md','research/SKILL-AUTHORING.md','research/COMPETITORS.md','docs/ru/START.md','docs/ru/ROADMAP.md','docs/ru/CONTENTS.md','docs/ru/SOURCES.md']
for p in required:
    if not (ROOT/p).exists(): errors.append(f'required file missing: {p}')

print(f'Skills checked: {len(skill_dirs)}')
print(f'Markdown files checked: {len(list(ROOT.rglob("*.md")))}')
print(f'Errors: {len(errors)} | Warnings: {len(warnings)}')
for e in errors: print('ERROR:',e)
for w in warnings: print('WARN:',w)
sys.exit(1 if errors else 0)
