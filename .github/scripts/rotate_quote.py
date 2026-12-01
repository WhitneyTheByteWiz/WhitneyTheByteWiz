import random
import re
from pathlib import Path

QUOTES = [
    "「七転び八起き」 — Fall seven times, stand up eight.",
    "「百戦百勝」 — A hundred battles, a hundred victories.",
    "「能ある鷹は爪を隠す」 — The hawk with great skill hides its talons.",
    "「初心忘るべからず」 — Never forget your beginner's mind.",
    "「石の上にも三年」 — Three years even on a stone — patience bears fruit.",
    "「危うきに近寄らず」 — Keep clear of danger, and danger keeps clear of you.",
    "「敗けは成功の母」 — Defeat is the mother of success.",
    "「静けさは力なり」 — Stillness is strength.",
    "「一撃必殺」 — One strike, certain finish.",
    "「千里の道も一歩から」 — A journey of a thousand miles begins with a single step.",
    "「知恵は刃より鋭し」 — Wisdom is sharper than any blade.",
    "「虎穴に入らずんば虎子を得ず」 — Enter the tiger's den, or the tiger's cub is never won.",
    "「水は器に従う」 — Water takes the shape of its vessel — adapt, endure.",
    "「花は桜木、人は武士」 — As the flower is the cherry blossom, so the person is the samurai.",
    "「滅びの道は善意で舗装されている」 — The road to ruin is paved with good intentions.",
]

MARKER_START = "<!--STARTS_HERE_QUOTE-->"
MARKER_END = "<!--ENDS_HERE_QUOTE-->"

readme = Path("README.md")
text = readme.read_text(encoding="utf-8")

pattern = re.compile(
    re.escape(MARKER_START) + r".*?" + re.escape(MARKER_END), re.DOTALL
)

quote = random.choice(QUOTES)
block = (
    f"{MARKER_START}\n"
    f'<p align="center">\n'
    f'  <i>「{quote.split(" — ")[0].strip("「」")}」{quote[quote.index(" — "):] if " — " in quote else quote}</i>\n'
    f"</p>\n"
    f"{MARKER_END}"
)

# Simpler: rebuild block cleanly
jp, _, rest = quote.partition(" — ")
if rest:
    block = (
        f"{MARKER_START}\n"
        f'<p align="center">\n'
        f'  <i>「{jp}」 — {rest}</i>\n'
        f"</p>\n"
        f"{MARKER_END}"
    )
else:
    block = (
        f"{MARKER_START}\n"
        f'<p align="center">\n'
        f"  <i>{quote}</i>\n"
        f"</p>\n"
        f"{MARKER_END}"
    )

new_text, count = pattern.subn(block, text)
if count != 1:
    raise SystemExit(f"markers not found exactly once (found {count})")

readme.write_text(new_text, encoding="utf-8")
print(f"rotated to: {quote}")
