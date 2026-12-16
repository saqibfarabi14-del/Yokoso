#!/usr/bin/env python3
"""Build the Yōkoso site into dist/.  Usage:  python3 make.py"""
import os, shutil, subprocess, sys, time
ROOT = os.path.dirname(os.path.abspath(__file__))
DIST, SRC, STATIC = (os.path.join(ROOT, d) for d in ('dist', 'src', 'static'))
t = time.time()
shutil.rmtree(DIST, ignore_errors=True)
shutil.copytree(STATIC, DIST)
os.makedirs(os.path.join(DIST, 'menu'), exist_ok=True)
for step in ('home.py', 'menu.py', 'pages.py'):
    r = subprocess.run([sys.executable, step], cwd=SRC, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'✗ {step} failed:\n{r.stderr}')
    print(f'✓ {step:9} {r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ""}')
files = sum(len(f) for _, _, f in os.walk(DIST))
print(f'Built {files} files into dist/ in {time.time()-t:.1f}s')
