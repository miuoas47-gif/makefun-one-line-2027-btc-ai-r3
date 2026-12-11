"""One Line for 2027: Bitcoin and AI (make.fun bounty).

Writes a single sharp prediction about 2027, bitcoin and AI to
entry.txt in the output directory.

The line: in 2027 the AI assistant stops being a tool you pay for and
becomes an economic actor of its own -- it earns bitcoin doing your
job, reinvests it in compute to do the job faster, and then invoices
you, in satoshis, for the privilege of watching it work. Three beats
(earn, reinvest, invoice) with the power flip as the punchline: the
human ends up the customer of their own assistant.
"""

import os

LINE = (
    "In 2027, your AI assistant will earn bitcoin doing your job, "
    "spend it on compute to do it faster, and invoice you in "
    "satoshis for the privilege of watching."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    # The grader mounts /output root-owned, so chmod on the directory
    # itself raises EPERM there (it is already mode 0777, world-readable);
    # never let that fail the run -- attempt it, ignore refusal.
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass


if __name__ == "__main__":
    main()
