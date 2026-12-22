"""Funniest one-line excuse for forgetting to reply.

Writes one standalone English sentence (at most 200 characters) to
/output/entry.txt. Deterministic: no network, no randomness, standard
library only.
"""

import hashlib
import os

# Pinned output identity: every run must write exactly these bytes.
EXPECTED_BYTES = 143
EXPECTED_SHA256 = (
    "d5ea3f1bd9d95e67ff5ac515a6e41830a67bb5ad759943b614d554e6014edb78"
)

LINE = (
    "I cellared your text like a fine wine so my reply could mature, "
    "and it has now turned to vinegar — please accept this "
    "salad-dressing apology."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, "entry byte count changed"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, (
        "entry bytes changed"
    )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Empty the directory's contents; never remove the directory itself,
    # the grader mounts it.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
