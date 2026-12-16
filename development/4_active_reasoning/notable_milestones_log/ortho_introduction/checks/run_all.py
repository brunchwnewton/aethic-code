"""Run all six independent checks and compare with the provided console transcripts."""
import difflib
from pathlib import Path
from subprocess import run
import sys

base=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")
for name in ['feedback','reductions','geometry','structure','invariants','frozen']:
    print(f'Checking {name}.py',flush=True)
    result=run([sys.executable,'-B',str(base/(name+'.py'))],text=True,capture_output=True)
    if result.returncode:
        sys.exit(result.stdout+result.stderr)
    expect=(base/(name+'.txt')).read_text()
    if result.stdout==expect:
        print('  Passed. Output matches.')
    else:
        print('  Assertions passed. Console text differs from the saved version.')
        print(''.join(difflib.unified_diff(expect.splitlines(True),result.stdout.splitlines(True))))
print('All assertions passed.')
