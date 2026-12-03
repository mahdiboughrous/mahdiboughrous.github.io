"""Generate the portfolio SVG and ICO favicons from exact quarter-circle geometry.

Geometry (centered at (cx, cy)):
  Four quarter-circles of radius R = d * sqrt(2) centered at (cx +/- d, cy +/- d).
  Each arc passes through (cx, cy) at its midpoint and terminates at the 8 vertices
  of a regular octagon of radius r_tip = 2 * d * sqrt(2) * sin(pi / 8).
"""

from __future__ import annotations

import math
import struct
import zlib
from pathlib import Path


def quarter_circle_arcs(cx: float, cy: float, r_tip: float) -> list[tuple[float, float, float, float, float]]:
    """Return 4 SVG arc tuples: (x1, y1, R, x2, y2) with sweep-flag=1."""
    d = r_tip / (2.0 * math.sqrt(2.0) * math.sin(math.pi / 8.0))
    r_arc = d * math.sqrt(2.0)
    offset = r_arc - d

    # Each tuple: (start_x, start_y, radius, end_x, end_y)
    return [
        # Center (cx - d, cy - d): from bottom-right tip to top-left? Wait:
        # Center (cx - d, cy + d): sweeps from 0 deg to -90 deg (counter-clockwise in math, clockwise in SVG y-down)
        (cx - d, cy + d - r_arc, r_arc, cx - d + r_arc, cy + d),
        # Center (cx + d, cy + d): sweeps from 180 deg to 270 deg
        (cx + d - r_arc, cy + d, r_arc, cx + d, cy + d - r_arc),
        # Center (cx + d, cy - d): sweeps from 90 deg to 180 deg
        (cx + d, cy - d + r_arc, r_arc, cx + d - r_arc, cy - d),
        # Center (cx - d, cy - d): sweeps from 0 deg to 90 deg
        (cx - d + r_arc, cy - d, r_arc, cx - d, cy - d + r_arc),
    ]


def build_svg(size: int = 64, r_tip: float = 21.5, stroke_width: float = 2.6) -> str:
    cx = cy = size / 2.0
    radius = size / 2.0
    arcs = quarter_circle_arcs(cx, cy, r_tip)
    paths = "\n".join(
        f'    <path d="M {x1:.3f} {y1:.3f} A {r:.3f} {r:.3f} 0 0 1 {x2:.3f} {y2:.3f}" />'
        for x1, y1, r, x2, y2 in arcs
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}">\n'
        f'  <circle cx="{cx:.0f}" cy="{cy:.0f}" r="{radius:.0f}" fill="#000000" />\n'
        f'  <g fill="none" stroke="#ffffff" stroke-width="{stroke_width}" stroke-linecap="butt">\n'
        f"{paths}\n"
        f"  </g>\n"
        f"</svg>\n"
    )


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    svg_path = root / "assets" / "img" / "favicon.svg"
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(build_svg(), encoding="utf-8")
    print(f"Wrote {svg_path}")


if __name__ == "__main__":
    main()
