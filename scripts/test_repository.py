#!/usr/bin/env python3
"""Smoke tests for repository structure and the portable skill installer."""
from pathlib import Path
import json, subprocess, sys, tempfile, unittest

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable

class RepositorySmokeTests(unittest.TestCase):
    def test_structural_validator(self):
        run = subprocess.run([PY, str(ROOT/'scripts/validate_repository.py')], cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertIn('Errors: 0', run.stdout)

    def test_skill_count_and_eval_coverage(self):
        skills = [p for p in (ROOT/'skills').iterdir() if p.is_dir() and (p/'SKILL.md').exists()]
        self.assertGreaterEqual(len(skills), 15)
        for skill in skills:
            data=json.loads((skill/'evals/evals.json').read_text(encoding='utf-8'))
            self.assertEqual(data['skill_name'], skill.name)
            self.assertGreaterEqual(len(data['evals']), 3)

    def test_all_skill_names_match_directories(self):
        for skill in (ROOT/'skills').iterdir():
            if not (skill/'SKILL.md').exists(): continue
            body=(skill/'SKILL.md').read_text(encoding='utf-8')
            self.assertIn(f'name: {skill.name}', body)

    def test_codex_project_install(self):
        with tempfile.TemporaryDirectory() as td:
            run=subprocess.run([PY,str(ROOT/'scripts/install_skills.py'),'--agent','codex','--target',td],cwd=ROOT,text=True,capture_output=True)
            self.assertEqual(run.returncode,0,run.stdout+run.stderr)
            self.assertTrue((Path(td)/'.agents/skills/socratic-tutor/SKILL.md').exists())

    def test_claude_project_install(self):
        with tempfile.TemporaryDirectory() as td:
            run=subprocess.run([PY,str(ROOT/'scripts/install_skills.py'),'--agent','claude','--target',td],cwd=ROOT,text=True,capture_output=True)
            self.assertEqual(run.returncode,0,run.stdout+run.stderr)
            self.assertTrue((Path(td)/'.claude/skills/1c-bsl-engineering/SKILL.md').exists())

    def test_install_is_idempotent_without_force(self):
        with tempfile.TemporaryDirectory() as td:
            cmd=[PY,str(ROOT/'scripts/install_skills.py'),'--agent','codex','--target',td,'--skill','socratic-tutor']
            first=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
            second=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
            self.assertEqual(first.returncode,0)
            self.assertEqual(second.returncode,0)
            self.assertIn('SKIP existing',second.stdout)

    def test_force_replaces_existing_and_keeps_backup(self):
        with tempfile.TemporaryDirectory() as td:
            dest=Path(td)/'.agents/skills/socratic-tutor'
            dest.mkdir(parents=True)
            (dest/'old.txt').write_text('old')
            run=subprocess.run([PY,str(ROOT/'scripts/install_skills.py'),'--agent','codex','--target',td,'--skill','socratic-tutor','--force'],cwd=ROOT,text=True,capture_output=True)
            self.assertEqual(run.returncode,0,run.stdout+run.stderr)
            self.assertTrue((dest/'SKILL.md').exists())
            backups=list(dest.parent.glob('socratic-tutor.backup-*'))
            self.assertEqual(len(backups),1)
            self.assertTrue((backups[0]/'old.txt').exists())

    def test_user_scope_defaults_to_home_argument(self):
        with tempfile.TemporaryDirectory() as td:
            run=subprocess.run([PY,str(ROOT/'scripts/install_skills.py'),'--agent','claude','--scope','user','--target',td,'--skill','socratic-tutor'],cwd=ROOT,text=True,capture_output=True)
            self.assertEqual(run.returncode,0,run.stdout+run.stderr)
            self.assertTrue((Path(td)/'.claude/skills/socratic-tutor/SKILL.md').exists())

    def test_unknown_skill_fails_cleanly(self):
        with tempfile.TemporaryDirectory() as td:
            run=subprocess.run([PY,str(ROOT/'scripts/install_skills.py'),'--agent','codex','--target',td,'--skill','missing-skill'],cwd=ROOT,text=True,capture_output=True)
            self.assertEqual(run.returncode,2)

    def test_language_entrypoints_and_readme_switcher(self):
        readme=(ROOT/'README.md').read_text(encoding='utf-8')
        self.assertIn('README.uk.md', readme)
        self.assertIn('README.en.md', readme)
        self.assertNotIn('GitHub Topics', readme)
        for path in ('README.md','README.uk.md','README.en.md'):
            self.assertTrue((ROOT/path).is_file(), path)
        for language in ('uk','en'):
            self.assertTrue((ROOT/'docs'/language/'README.md').is_file())

    def test_first_stock_lab_oracle(self):
        run=subprocess.run([PY,str(ROOT/'scripts/test_labs.py')],cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(run.returncode,0,run.stdout+run.stderr)
        self.assertIn('Lab fixtures: PASS',run.stdout)

if __name__=='__main__':
    unittest.main(verbosity=2)
