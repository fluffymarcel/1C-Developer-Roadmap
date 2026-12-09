#!/usr/bin/env python3
"""Install portable Agent Skills into Codex or Claude Code directories."""
from pathlib import Path
import argparse, shutil, sys, datetime

ROOT=Path(__file__).resolve().parents[1]

def main():
    ap=argparse.ArgumentParser(description='Install shared 1C Agent Skills')
    ap.add_argument('--agent',choices=['codex','claude'],required=True)
    ap.add_argument('--target',default=None,help='Project root; for user scope defaults to home directory')
    ap.add_argument('--scope',choices=['project','user'],default='project')
    ap.add_argument('--skill',default='all',help='Skill folder name or all')
    ap.add_argument('--force',action='store_true',help='Backup and replace existing skill folder')
    args=ap.parse_args()

    if args.scope=='user':
        base=Path(args.target).expanduser().resolve() if args.target else Path.home().resolve()
    else:
        base=Path(args.target or '.').expanduser().resolve()

    dest_root=base/('.agents/skills' if args.agent=='codex' else '.claude/skills')
    sources=sorted(p for p in (ROOT/'skills').iterdir() if p.is_dir() and (p/'SKILL.md').exists())
    if args.skill!='all':
        sources=[p for p in sources if p.name==args.skill]
    if not sources:
        print('No matching skill found.',file=sys.stderr)
        return 2

    dest_root.mkdir(parents=True,exist_ok=True)
    installed=[]; skipped=0
    for src in sources:
        dst=dest_root/src.name
        if dst.exists():
            if not args.force:
                print(f'SKIP existing: {dst} (use --force to replace)')
                skipped+=1
                continue
            stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
            backup=dst.with_name(dst.name+'.backup-'+stamp)
            shutil.move(str(dst),str(backup))
            print(f'BACKUP: {backup}')
        shutil.copytree(src,dst)
        installed.append(src.name)
        print(f'INSTALLED: {dst}')

    print(f'Installed {len(installed)} skill(s) for {args.agent}; skipped {skipped}.')
    return 0

if __name__=='__main__':
    sys.exit(main())
