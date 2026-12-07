"""Refresh the Workbench card from the public Tokscale profile."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen


PROFILE_URL = "https://tokscale.ai/api/users/Misty4119?period=all"
CARD = Path(__file__).resolve().parents[1] / "assets/dashboard/ai-usage.svg"


def compact(number):
    for scale, suffix in ((10**12, "T"), (10**9, "B"), (10**6, "M"), (10**3, "K")):
        if number >= scale:
            return f"{number / scale:.1f}{suffix}"
    return f"{number:,}"


def render(profile):
    if profile["user"]["username"].casefold() != "misty4119":
        raise ValueError("Tokscale returned a different profile")

    stats = profile["stats"]
    counts = [stats[key] for key in (
        "totalTokens", "sessionCount", "activeDays", "cacheReadTokens"
    )]
    if any(type(value) is not int or value < 0 for value in counts):
        raise ValueError("Tokscale returned invalid counts")
    tokens, sessions, days, cache = counts
    if tokens == 0 or cache > tokens or days > 367:
        raise ValueError("Tokscale returned inconsistent usage totals")

    updated = datetime.fromisoformat(profile["updatedAt"])
    if updated.utcoffset() is None:
        raise ValueError("Tokscale timestamp must include a timezone")
    updated = updated.astimezone(timezone.utc).strftime("%d %b %Y").upper()
    share = cache / tokens

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="864" height="245" viewBox="0 0 864 245" role="img" aria-labelledby="title description">
  <title id="title">AI usage on Tokscale</title>
  <desc id="description">{tokens:,} lifetime tokens, {sessions:,} lifetime sessions, {days} active days in the past year, and {share:.1%} cache reads. Tokscale update: {updated} UTC.</desc>
  <rect x="1" y="1" width="862" height="243" rx="13" fill="#1b1c20" stroke="#484349" stroke-width="2"/>
  <text x="28" y="40" fill="#ffac6d" font-family="system-ui, sans-serif" font-size="24" font-weight="700">AI USAGE</text>
  <text x="832" y="40" text-anchor="end" fill="#c9beaf" font-family="monospace" font-size="14">TOKSCALE / {updated}</text>
  <g fill="#232328" stroke="#4a4147">
    <rect x="28.5" y="62.5" width="260" height="93" rx="8"/>
    <rect x="300.5" y="62.5" width="260" height="93" rx="8"/>
    <rect x="572.5" y="62.5" width="260" height="93" rx="8"/>
  </g>
  <g font-family="system-ui, sans-serif" font-size="40" font-weight="700">
    <text x="42" y="104" fill="#ffac6d">{compact(tokens)}</text>
    <text x="314" y="104" fill="#c9baf5">{sessions:,}</text>
    <text x="586" y="104" fill="#a4e6ce">{days}</text>
  </g>
  <g fill="#f2e9d8" font-family="monospace" font-size="19">
    <text x="42" y="142">Lifetime tokens</text>
    <text x="314" y="142">Lifetime sessions</text>
    <text x="586" y="142">Active days (1y)</text>
  </g>
  <rect x="28" y="179" width="808" height="12" rx="6" fill="#544c50"/>
  <rect x="28" y="179" width="{share * 808:.2f}" height="12" rx="6" fill="#ffac6d"/>
  <g font-family="monospace" font-size="18">
    <text x="28" y="218" fill="#ffac6d">{share:.1%} cache reads</text>
    <text x="834" y="218" text-anchor="end" fill="#c9beaf">Share of tracked tokens</text>
  </g>
</svg>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=CARD)
    args = parser.parse_args()
    request = Request(PROFILE_URL, headers={"Accept": "application/json"})
    with urlopen(request, timeout=20) as response:
        profile = json.load(response)

    # Validate and render before replacing the last published snapshot.
    card = render(profile)
    args.output.write_text(card, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
