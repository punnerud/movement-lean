"""Run one subcommand of hypotheses.py on Modal, behind a spending guard.

    ../.venv/bin/python modal_run.py [--cpu 2] [--mem-gib 8] [--minutes 60] <subcommand> [args ...]
    ../.venv/bin/python modal_run.py [--cpu 2] [--mem-gib 8] [--minutes 30] --lean [target]
    ../.venv/bin/python modal_run.py [--cpu 2] [--mem-gib 4] [--minutes 30] --script drafts/<file>.py [args ...]
    ../.venv/bin/python modal_run.py --spent

With --lean the Lean project in the directory above is built instead (`lake build <target>`, default
Movement.Hypotheses): the image holds the toolchain of `lean-toolchain` and Mathlib's prebuilt files at
the revision of `lake-manifest.json`, so only the project's own files are compiled.

The run gets a fixed number of cores and a hard memory limit, so its cost has a ceiling known before it
starts: minutes x (cores x core rate + GiB x memory rate), the rates fetched from Modal at that moment.
The run is refused if this project's spending today (Modal's own report for its two apps, OWN_APPS,
days counted in UTC) plus the ceilings of runs started here in the last three hours (they may not be in
the report yet) plus this run's ceiling would pass DAILY_CAP. Other projects in the same workspace are
not counted (changed 12 Dec: the cap is for this project's own runs). No GPU is ever asked for.

With --script a draft file inside analyzer/ is run instead of hypotheses.py (cwd analyzer/, PYTHONPATH set to
it, so a draft can `from hypotheses import *`).

Runs may be started from several processes at once (parallel agents): the guard and the ledger write sit
under one file lock, so two runs cannot pass the cap together, and at most SLOTS launcher processes are
alive at once on this machine (each holds a slot lock; the others wait), because the server has little memory.

The image holds numpy and scipy at the versions of the local .venv, and the analyzer's Python files and
data. The Rust kernel (cikernel) and its cache are left out, so subcommands that need it do not run here.
"""

import fcntl
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import modal

DAILY_CAP = 4.80          # dollars a day for this project's own apps; the limit asked for is 5
OWN_APPS = ("analyzer-run", "lean-build")
LEDGER = Path.home() / ".modal_spend_ledger.jsonl"
LOCK = Path.home() / ".modal_spend_ledger.lock"
SLOT_DIR = Path.home() / ".modal_slots"
SLOTS = 8                 # launcher processes alive at once on this machine
HERE = Path(__file__).resolve().parent

CPU, MEM_GIB, MINUTES = 2.0, 8, 60
ARGS = []
if __name__ == "__main__":
    rest = sys.argv[1:]
    while rest and rest[0] in ("--cpu", "--mem-gib", "--minutes"):
        if rest[0] == "--cpu":
            CPU = float(rest[1])
        elif rest[0] == "--mem-gib":
            MEM_GIB = int(rest[1])
        else:
            MINUTES = int(rest[1])
        rest = rest[2:]
    ARGS = rest

THREADS = str(max(1, int(CPU)))
image = (modal.Image.debian_slim(python_version="3.12")
         .pip_install("numpy==2.5.5", "scipy==1.18.1")
         .env({k: THREADS for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
                                    "VECLIB_MAXIMUM_THREADS", "RAYON_NUM_THREADS")}))
if modal.is_local():
    image = image.add_local_dir(str(HERE), "/root/analyzer",
                                ignore=["ci_cache", "cikernel", "__pycache__", "*.md", "modal_run.py"])

app = modal.App("analyzer-run")

lean_image = modal.Image.debian_slim(python_version="3.12")
if modal.is_local():
    ROOT = HERE.parent
    lean_image = (lean_image.apt_install("curl", "git", "ca-certificates")
                  .run_commands("curl -sSf https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh"
                                " | sh -s -- -y --default-toolchain none")
                  .env({"PATH": "/root/.elan/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"})
                  .add_local_file(str(ROOT / "lean-toolchain"), "/root/proj/lean-toolchain", copy=True)
                  .add_local_file(str(ROOT / "lakefile.toml"), "/root/proj/lakefile.toml", copy=True)
                  .add_local_file(str(ROOT / "lake-manifest.json"), "/root/proj/lake-manifest.json", copy=True)
                  .run_commands("cd /root/proj && lake exe cache get")
                  .add_local_file(str(ROOT / "Movement.lean"), "/root/proj/Movement.lean")
                  .add_local_dir(str(ROOT / "Movement"), "/root/proj/Movement"))

lean_app = modal.App("lean-build")


@lean_app.function(image=lean_image, cpu=(CPU, CPU), memory=(2048, MEM_GIB * 1024), timeout=MINUTES * 60,
                   max_containers=1, retries=0)
def lean_build(target):
    import subprocess as sp
    env = dict(os.environ, LEAN_NUM_THREADS=THREADS,
               PATH="/root/.elan/bin:" + os.environ.get("PATH", "/usr/local/bin:/usr/bin:/bin"))
    again = target.endswith("+again")                # timing aid: build, touch the file, build once more in the warm container
    target = target.removesuffix("+again")
    t0 = time.time()
    p = sp.run(["lake", "build", target], cwd="/root/proj", env=env, stdout=sp.PIPE, stderr=sp.STDOUT, text=True)
    out, first = p.stdout, time.time() - t0
    if again:
        path = "/root/proj/" + target.replace(".", "/") + ".lean"
        with open(path, "a") as f:
            f.write("\n-- touched\n")
        t1 = time.time()
        p = sp.run(["lake", "build", target], cwd="/root/proj", env=env, stdout=sp.PIPE, stderr=sp.STDOUT, text=True)
        out += f"\n[first build {first:.0f} s; second build in the warm container {time.time() - t1:.0f} s]\n" + p.stdout[-300:]
    return p.returncode, out, time.time() - t0


@app.function(image=image, cpu=(CPU, CPU), memory=(1024, MEM_GIB * 1024), timeout=MINUTES * 60,
              max_containers=1, retries=0)
def run(args):
    import subprocess as sp
    t0 = time.time()
    if args and args[0] == "--script":
        cmd = [sys.executable, "-u", *args[1:]]
    else:
        cmd = [sys.executable, "-u", "hypotheses.py", *args]
    p = sp.run(cmd, cwd="/root/analyzer", env=dict(os.environ, PYTHONPATH="/root/analyzer"),
               stdout=sp.PIPE, stderr=sp.STDOUT, text=True)
    return p.returncode, p.stdout, time.time() - t0


def _modal(*a):
    exe = str(Path(sys.executable).parent / "modal")
    return json.loads(subprocess.run([exe, *a, "--json"], check=True, capture_output=True, text=True).stdout)


def spent_today():
    """(Modal's report for today for this project's apps, ceilings of recent runs from here, whole workspace)."""
    rows = _modal("billing", "report", "--for", "today")
    reported = sum(float(r["cost"]) for r in rows if r.get("description") in OWN_APPS)
    spent_today.workspace = sum(float(r["cost"]) for r in rows)
    recent, now = 0.0, time.time()
    if LEDGER.exists():
        for line in LEDGER.read_text().splitlines():
            e = json.loads(line)
            if now - e["t"] < 3 * 3600:
                recent += e["ceiling"]
    return reported, recent


def take_slot():
    """Hold one of SLOTS lock files for the life of this process; wait while all are taken."""
    SLOT_DIR.mkdir(exist_ok=True)
    waited = False
    while True:
        for i in range(SLOTS):
            f = open(SLOT_DIR / f"slot{i}", "a")
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                if waited:
                    print(f"[modal_run] got slot {i} after waiting", file=sys.stderr)
                return f
            except BlockingIOError:
                f.close()
        if not waited:
            print(f"[modal_run] all {SLOTS} slots taken; waiting", file=sys.stderr)
            waited = True
        time.sleep(5)


def main():
    if ARGS == ["--spent"] or not ARGS:
        reported, recent = spent_today()
        print(f"today (UTC), this project's apps, Modal's report: ${reported:.4f}   "
              f"(whole workspace ${spent_today.workspace:.4f}, not counted)")
        print(f"ceilings of runs from here in the last three hours: ${recent:.4f}   daily cap: ${DAILY_CAP:.2f}")
        if not ARGS:
            print(__doc__)
        return 0
    if ARGS[0] == "--script" and (len(ARGS) < 2 or not (HERE / ARGS[1]).is_file()):
        print("[modal_run] --script needs a file inside analyzer/", file=sys.stderr)
        return 2
    slot = take_slot()                               # held until the process ends
    rates = _modal("billing", "rates")
    per_hour = CPU * float(rates["cpu_hour_cost"]) + MEM_GIB * float(rates["mem_gib_hour_cost"])
    ceiling = per_hour * MINUTES / 60.0
    with open(LOCK, "a") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)               # guard and ledger write as one step
        reported, recent = spent_today()
        print(f"[modal_run] {CPU:g} cores, {MEM_GIB} GiB limit, {MINUTES} min limit: at most ${ceiling:.4f} "
              f"(${per_hour:.4f} an hour); today ${reported:.4f} reported + ${recent:.4f} recent ceilings; "
              f"cap ${DAILY_CAP:.2f}", file=sys.stderr)
        if reported + recent + ceiling > DAILY_CAP:
            print("[modal_run] refused: this run could take the day past the cap", file=sys.stderr)
            return 2
        with LEDGER.open("a") as f:
            f.write(json.dumps({"t": time.time(), "args": ARGS, "ceiling": round(ceiling, 6)}) + "\n")
        os.chmod(LEDGER, 0o600)
    t0 = time.time()
    if ARGS[0] == "--lean":
        with lean_app.run():
            code, out, inside = lean_build.remote(ARGS[1] if len(ARGS) > 1 else "Movement.Hypotheses")
    else:
        with app.run():
            code, out, inside = run.remote(ARGS)
    sys.stdout.write(out)
    took = time.time() - t0
    print(f"[modal_run] exit {code}, {inside:.0f} s inside the container, {took:.0f} s from start to answer "
          f"(image build and start included)", file=sys.stderr)
    return code


if __name__ == "__main__":
    sys.exit(main())
