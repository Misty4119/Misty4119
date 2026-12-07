"""Place Platane/snk's animated SVG inside the Workbench activity card."""

import sys
from pathlib import Path
from xml.etree import ElementTree


def frame(animation):
    root = ElementTree.fromstring(animation)
    if root.tag != "{http://www.w3.org/2000/svg}svg" or not root.get("viewBox"):
        raise ValueError("Expected a snake SVG with a viewBox")
    # Keep the action's animation markup and styles intact.
    _, _, content = animation[animation.index("<svg"):].partition(">")
    content, closing, _ = content.rpartition("</svg>")
    if not closing:
        raise ValueError("Expected a closing SVG element")

    view_box = " ".join(str(float(value)) for value in root.attrib["viewBox"].split())
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="864" height="236" viewBox="0 0 864 236" role="img" aria-labelledby="title">
  <title id="title">GitHub activity contribution snake</title>
  <rect x="1" y="1" width="862" height="234" rx="13" fill="#1b1c20" stroke="#484349" stroke-width="2"/>
  <text x="28" y="40" fill="#a4e6ce" font-family="system-ui, sans-serif" font-size="24" font-weight="700">GITHUB ACTIVITY</text>
  <text x="834" y="40" text-anchor="end" fill="#c9beaf" font-family="monospace" font-size="14">CONTRIBUTION SNAKE</text>
  <svg x="15" y="44" width="834" height="182" viewBox="{view_box}">{content}</svg>
</svg>
'''


if __name__ == "__main__":
    path = Path(sys.argv[1])
    path.write_text(frame(path.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
