from pathlib import Path
import subprocess, sys
root=Path(__file__).resolve().parents[1]
out=root/'results'/'rerun'; out.mkdir(exist_ok=True)
for n in [2,3,4,5,9,13,14,15,16,17,18]:
    r=subprocess.run([sys.executable,str(root/'analysis'/f'step{n}.py')],capture_output=True,text=True,cwd=root)
    (out/f'step{n}.txt').write_text(r.stdout)
    (out/f'step{n}_stderr.txt').write_text(r.stderr)
    print(f'Step {n}: exit {r.returncode}',flush=True)
    if r.returncode: sys.exit(r.returncode)

