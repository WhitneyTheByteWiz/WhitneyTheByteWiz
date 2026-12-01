import json
import os
import urllib.request
from pathlib import Path

OWNER = "WhitneyTheByteWiz"
OUT = Path("dist/contribution-grid.svg")

PALETTE = {
    "bg": "#0D0D0D",
    "empty": "#1F1F1F",
    "1": "#3A3A3A",
    "2": "#6A6A6A",
    "3": "#9A9A9A",
    "4": "#C9A44C",  # aged gold
}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            weekday
          }
        }
      }
    }
  }
}
"""


def fetch():
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("no token")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": OWNER}}).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "User-Agent": "contrib-grid",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(data["errors"])
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def level(count):
    if count == 0:
        return 0
    if count <= 2:
        return 1
    if count <= 5:
        return 2
    if count <= 9:
        return 3
    return 4


def render(cal):
    cell, gap, pad_l, pad_t = 12, 3, 44, 28
    weeks = cal["weeks"]
    cols = len(weeks)
    width = pad_l + cols * (cell + gap) + 12
    height = pad_t + 7 * (cell + gap) + 46

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="\'Noto Serif JP\', Georgia, serif">',
        f'<rect width="{width}" height="{height}" fill="{PALETTE["bg"]}" rx="8"/>',
        f'<rect x="6" y="6" width="{width-12}" height="{height-12}" fill="none" '
        f'stroke="#C9A44C" stroke-width="1" opacity="0.35" rx="6"/>',
        f'<text x="{pad_l}" y="18" font-size="12" fill="#E8E2D4" letter-spacing="3">'
        f'貢献 · {cal["totalContributions"]} contributions</text>',
    ]

    # weekday labels
    for wd, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        y = pad_t + wd * (cell + gap) + cell - 2
        parts.append(
            f'<text x="{pad_l-8}" y="{y}" font-size="9" fill="#6A6A6A" '
            f'text-anchor="end">{label}</text>'
        )

    # month labels
    last_month = None
    for i, week in enumerate(weeks):
        first_day = week["contributionDays"][0]
        m = int(first_day["date"][5:7]) - 1
        if m != last_month:
            last_month = m
            x = pad_l + i * (cell + gap)
            parts.append(
                f'<text x="{x}" y="{pad_t-6}" font-size="9" fill="#8A8A8A">{MONTHS[m]}</text>'
            )

    # cells with staggered shimmer on gold
    gi = 0
    for i, week in enumerate(weeks):
        for day in week["contributionDays"]:
            lvl = level(day["contributionCount"])
            x = pad_l + i * (cell + gap)
            y = pad_t + day["weekday"] * (cell + gap)
            fill = PALETTE["empty"] if lvl == 0 else PALETTE[str(lvl)]
            if lvl == 4:
                begin = f'{(gi % 12) * 0.35:.2f}s'
                parts.append(
                    f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" '
                    f'fill="{fill}" rx="2.5" opacity="0.9">'
                    f'<animate attributeName="opacity" values="0.75;1;0.75" '
                    f'dur="3.5s" begin="{begin}" repeatCount="indefinite"/></rect>'
                )
                gi += 1
            else:
                parts.append(
                    f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" '
                    f'fill="{fill}" rx="2.5"/>'
                )

    # legend
    ly = pad_t + 7 * (cell + gap) + 18
    parts.append(f'<text x="{pad_l}" y="{ly}" font-size="9" fill="#6A6A6A">少</text>')
    lx = pad_l + 16
    for key in ("empty", "1", "2", "3", "4"):
        parts.append(
            f'<rect x="{lx}" y="{ly-8}" width="10" height="10" fill="{PALETTE[key]}" rx="2"/>'
        )
        lx += 14
    parts.append(f'<text x="{lx+2}" y="{ly}" font-size="9" fill="#6A6A6A">多</text>')

    parts.append("</svg>")
    return "\n".join(parts)


cal = fetch()
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(render(cal), encoding="utf-8")
print(f"wrote {OUT} ({cal['totalContributions']} contributions)")
