"""Render weekly activity from GitHub's public contribution calendar."""
import json
import sys
from pathlib import Path

calendar = json.load(sys.stdin)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks = [[day["contributionCount"] for day in w["contributionDays"]] for w in calendar["weeks"]]
counts = [n for week in weeks for n in week]
streak = best = 0
for n in counts:
    streak = streak + 1 if n else 0
    best = max(best, streak)
totals = list(map(sum, weeks))
peak = max(1, max(totals))
bars = []
for i, n in enumerate(totals):
    height = 2 + 67 * n / peak
    x = 650 + 356 * i / max(1, len(totals) - 1)
    color = "#42d7e9" if n else "#385472"
    bars.append(f'<rect x="{x:.1f}" y="{104-height:.1f}" width="4.5" height="{height:.1f}" rx="2" fill="{color}"/>')
labels = []
for x, value, title in [(34, sum(counts), "Contributions"), (252, sum(n > 0 for n in counts), "Active days"), (443, best, "Best streak (days)")]:
    labels.append(f'<text x="{x}" y="69" font-size="44" font-weight="700" fill="#f3faff">{value}</text>')
    labels.append(f'<text x="{x}" y="102" font-size="19" fill="#acc6db">{title}</text>')
Path("dist/activity.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 138" width="1040" height="138">
<title>Past year: {sum(counts)} contributions over {sum(n > 0 for n in counts)} active days. Longest streak: {best} day{'s' if best != 1 else ''}.</title>
<rect width="1040" height="138" rx="17" fill="#0b192e"/>
<g font-family="Segoe UI,Arial,sans-serif">{''.join(labels)}
<text x="650" y="32" font-size="15" fill="#9fbdd3" letter-spacing="2">WEEKLY ACTIVITY</text></g>
{''.join(bars)}</svg>""", encoding="utf-8")
