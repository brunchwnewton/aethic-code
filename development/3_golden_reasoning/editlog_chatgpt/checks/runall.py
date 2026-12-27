"""Run all six self-contained checks using Python 3.10+."""
from pathlib import Path
import subprocess,sys
folder=Path(__file__).resolve().parent
for f in ('tournament','verify_bracket','limits','paths','checks','horizon_checks'):
    print('\n'+f+'.py',flush=True)
    subprocess.run([sys.executable,'-B',f+'.py'],cwd=folder,check=True)
