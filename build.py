"""Run from any directory with python3 build.py path/to/main.tex."""
import sys, subprocess as sp, re
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else 'main.tex').resolve(strict=True)
if p.suffix!='.tex': raise SystemExit('Expected a .tex file')
def run(*cmd): sp.run(cmd,cwd=p.parent,check=True)
def xe(): run('xelatex','-no-shell-escape','-halt-on-error','-file-line-error','-interaction=nonstopmode',p.name)
xe()
if '--bib' in sys.argv[2:]: run('biber',p.stem)
xe()
xe()
issues=[s for s in p.with_suffix('.log').read_text(errors='replace').splitlines() if re.search(r'Overfull |Missing character|undefined references|undefined citations|multiply defined|Rerun to get|Label.s. may have changed|Please \(re\)run Biber|destination with the same identifier',s,re.I)]
if issues: raise SystemExit('\n'.join(issues))
print(p.with_suffix('.pdf'))
