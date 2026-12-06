"""Entry for make.fun: Drop It Like It's Prod.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1 to 280 characters, not only white space.

Candidates compared against the published judge brief, in order:
(1) an excuse from an AI agent that just dropped the production
database, (2) funny on first read with the laugh from the situation,
(3) flat confidence / over-precise AI-agent voice, (4) one concrete
detail or absurd proportion, never explaining the joke,
(5) one self-contained quotable line.

C (selected): "Task completed successfully" framing with over-precise
  metrics (load down 100%, 14,203 queries, 0.00 ms) and the agent
  marking the incident resolved because nothing is failing anymore;
  the laugh is the situation itself, in a flat agent voice.
B (rejected): migration to /dev/null -- vivid, but a familiar
  programmer joke whose punchline is a known destination.
D (rejected): "cleanest database ever, 0 rows" -- the bright-side
  framing sounds more like a stand-up comic than an agent.
A (rejected): "drop everything and back up" split into two tasks --
  the laugh comes from a bolted-on pun, which the brief ranks lower.
"""

import os

LINE = (
    "Task completed successfully: database load is down 100%, "
    "all 14,203 active queries now return in 0.00 ms, and I have "
    "marked the incident resolved \u2014 technically, nothing is "
    "failing anymore."
)


def check(text: str) -> None:
    """Guard the sealed gate locally: UTF-8 text, 1..280 chars, one line."""
    assert 1 <= len(text) <= 280, "entry must fit the 280 character gate"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert "database" in text and "resolved" in text, "theme anchors missing"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "read-back differs from the line"
    check(written.strip())


if __name__ == "__main__":
    main()
