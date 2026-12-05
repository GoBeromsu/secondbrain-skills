"""One caller for the Obsidian CLI, shared by save.py, export.py and place.py."""
import subprocess
import sys


def obsidian(*args, timeout=120):
    """Run `obsidian <args>`; return (returncode, stdout, stderr). A missing CLI or timeout is returncode 127/124."""
    try:
        r = subprocess.run(["obsidian", *args], capture_output=True, text=True, timeout=timeout)
    except OSError as e:
        return 127, "", str(e)
    except subprocess.TimeoutExpired as e:
        return 124, "", str(e)
    return r.returncode, r.stdout, r.stderr


def cli(*args, timeout=120):
    """(stdout, stderr) of `obsidian <args>`, stripped. Exits 1 with `obsidian CLI failed: …` when the CLI is
    missing or times out; any other exit status is the caller's to judge from the output, as before."""
    code, out, err = obsidian(*args, timeout=timeout)
    if code in (124, 127) and not out:
        sys.exit(f"obsidian CLI failed: {err}")
    return out.strip(), err.strip()
