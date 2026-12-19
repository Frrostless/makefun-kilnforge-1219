"""The Funniest Three-Word Production Outage Alert - entry program.

Writes one line, a three-word production outage alert followed by a
brief parenthetical reason (at most 140 characters), to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The
line was picked from an 18-candidate pool across six premise
clusters; five finalists are committed as successive revisions,
champion last. This revision: 1 of 5, staging has three users.
"""

import os

LINE = "Staging Was Fine (staging has three users, and all three are us)"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
