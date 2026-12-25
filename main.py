# One Percent, One Last Line — entry for
# u-luna-dev-one-percent-one-last-line-5ede3de4 (make.fun).
#
# One dramatic, funny final line from a smartphone at 1 percent battery,
# under 160 characters. The joke is built for the published judge brief:
# on-topic at once ("My last words", "final 1%"), a clean everyday laugh
# (spending the last charge watching a battery-saving video instead of
# using the phone to get home), the dying phone's own first-person voice,
# and the punch saved for the final words, "saving battery".
#
# Deterministic pure-stdlib program: the same bytes on every run, no
# randomness, no network, no I/O besides the single output file.
import os

LINE = (
    "My last words: I could've guided you home, but you spent my "
    "final 1% watching a video on saving battery."
)


def main():
    # Gate self-check: UTF-8 text of 1 to 159 characters, not only
    # white space. Fail loudly rather than write an invalid entry.
    assert 1 <= len(LINE) <= 159, len(LINE)
    assert LINE.strip(), "entry must not be only white space"
    LINE.encode("utf-8")

    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
