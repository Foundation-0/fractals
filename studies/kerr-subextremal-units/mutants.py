"""Change one equation at a time. Each change must fail an arithmetic check."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


# The last column names the check that should detect the error.
changes = [
    ("2*t/(1 + t*t)", "2*t/(1 - t*t)", "horizon chart"),
    ("t = chi/(1+s)", "t = chi/(1-s)", "Pell branch"),
    ("q = C*t", "q = C*t*t", "Pell branch"),
    ("k = e*int(q)", "k = -e*int(q)", "Pell branch"),
    ("k*k == L+e", "k*k == L-e", "Pell branch"),
    ("K + 2*n, K + n", "K + n, K + n", "signed Pell recurrence"),
    ("r = -e*K", "r = e*K", "factorisation"),
    ("27*K*K", "26*K*K", "discriminant"),
    ("8*n*n, 6*k*side", "8*n*n, -6*k*side", "Pell branch"),
    ("q == 1 and n.denominator == 1", "q == 1", "nonintegral monic cubic"),
    ("q == 1 and", "q == -1 and", "cubic locus"),
    ("return units, -1", "return units, 1", "cubic locus"),
    ("- e*C*C", "+ e*C*C", "extended integer labels"),
    ("k*(A+2*e)*chi", "k*(A+e)*chi", "extended integer labels"),
    ("-1 if A > 0 else 1", "1 if A > 0 else -1", "extended integer labels"),
    ("3*m + 4*K", "3*m + 2*K", "second Pell equation"),
    ("if z > 1:", "if z < 1:", "below fold"),
    ("+ 20*u*u*v*v", "+ 19*u*u*v*v", "trace four descent"),
]


def run(path, *args):
    return subprocess.run([sys.executable, "-I", "-O", "-B", "-W", "error", str(path), *args],
                          capture_output=True, check=False)


def main():
    source = Path(__file__).with_name("verify.py").read_text(encoding="utf-8")
    with TemporaryDirectory() as folder:
        path = Path(folder)/"verify.py"
        path.write_text(source, encoding="utf-8")
        control = run(path, "--emit")
        if control.returncode or control.stderr or not control.stdout:
            raise AssertionError("unmodified control failed")
        for before, after, reason in changes:
            if source.count(before) != 1:
                raise AssertionError("ambiguous change " + before)
            path.write_text(source.replace(before, after), encoding="utf-8")
            result = run(path, "--emit")
            error = result.stderr.decode().strip()
            if result.returncode != 1 or not error.endswith("AssertionError: " + reason):
                raise AssertionError((before, reason, error))
    print(json.dumps({"mutants_killed": len(changes)}))


if __name__ == "__main__":
    main()
