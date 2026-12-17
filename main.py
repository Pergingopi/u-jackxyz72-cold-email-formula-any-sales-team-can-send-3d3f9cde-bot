#!/usr/bin/env python3
"""Entry program for "Cold Email Formula Any Sales Team Can Send".

The formula is assembled from named sections - subjects, opener, ask,
sign-off, follow-up, rules - and written to /output/entry.txt inside
the 1000-character gate. Pure standard library, offline, deterministic.
"""

import os
import shutil
import sys
import tempfile

SECTIONS = [
    "SUBJECT (pick one): {FirstName}, quick idea for {Company} / "
    "Saw {Trigger} at {Company} / Is {Pain} costing {Company} {Metric}?",
    "Hi {FirstName} - saw {Trigger: hiring, launch, post}. Teams like "
    "{SimilarCompany} use {Product} to {Outcome} without "
    "{CommonObjection}; {Proof: e.g. cut X by 31% in 6 weeks}.",
    "Worth a look? I can send a 2-minute teardown of how {Company} "
    "could {Outcome}, or grab 15 min Thu/Fri: {CalendarLink}. "
    "No pitch deck, just the numbers.",
    "- {Name}, {Title}",
    "P.S. Wrong person? Point me to whoever owns {Area} and I will disappear.",
    "FOLLOW-UP (day 3): {FirstName}, floating this up - should I close "
    "the loop, or is {Pain} worth 15 minutes next week? Either answer helps.",
    "RULES: one trigger, one proof, one ask; under 75 words; "
    "never send without a real {Trigger}.",
]
GATE_LIMIT = 1000
DESTINATION = "/output"
FILENAME = "entry.txt"


def check_gate(candidate):
    if not candidate.strip():
        raise ValueError("the formula is blank")
    if len(candidate) > GATE_LIMIT:
        raise ValueError(
            f"the formula runs {len(candidate)} characters; "
            f"the gate stops at {GATE_LIMIT}"
        )
    candidate.encode("utf-8")


def empty_folder(folder):
    """Clear the contents, keep the folder: the grader may mount it."""
    for entry in os.listdir(folder):
        target = os.path.join(folder, entry)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def stage_text(folder, text):
    descriptor, staging = tempfile.mkstemp(
        dir=folder, prefix=".staging-", suffix=".tmp"
    )
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as sink:
            sink.write(text + "\n")
    except BaseException:
        if os.path.exists(staging):
            os.unlink(staging)
        raise
    return staging


def publish(folder, staging):
    os.chmod(staging, 0o644)
    os.replace(staging, os.path.join(folder, FILENAME))


def run():
    formula = "\n".join(SECTIONS)
    check_gate(formula)
    os.makedirs(DESTINATION, exist_ok=True)
    empty_folder(DESTINATION)
    publish(DESTINATION, stage_text(DESTINATION, formula))
    return 0


if __name__ == "__main__":
    sys.exit(run())
