#!/usr/bin/env python3
"""
pixel_compile.py — Zero-Dependency 16x16 Pixel Matrix to Single-Path SVG Compiler.

Compiles a 16x16 ASCII pixel grid ('.' = empty, '#' = filled) into a clean,
zero-seam orthogonal SVG (<path fill="currentColor" fill-rule="evenodd"/>).

Usage:
  python3 scripts/pixel_compile.py input_grid.txt output_icon.svg
"""

from __future__ import annotations

import sys
from pathlib import Path


def grid_to_svg_path(rows: list[str], size: int = 16) -> str:
    if len(rows) != size:
        raise ValueError(f"Expected {size} rows, got {len(rows)}")
    filled: set[tuple[int, int]] = set()
    for y, row in enumerate(rows):
        if len(row) != size:
            raise ValueError(f"Row {y} length {len(row)} != {size}")
        for x, ch in enumerate(row):
            if ch == "#":
                filled.add((x, y))

    out_edges: dict[tuple[int, int], list[tuple[int, int]]] = {}

    def add_edge(p1: tuple[int, int], p2: tuple[int, int]) -> None:
        out_edges.setdefault(p1, []).append(p2)

    for x, y in filled:
        if (x, y - 1) not in filled:
            add_edge((x, y), (x + 1, y))
        if (x + 1, y) not in filled:
            add_edge((x + 1, y), (x + 1, y + 1))
        if (x, y + 1) not in filled:
            add_edge((x + 1, y + 1), (x, y + 1))
        if (x - 1, y) not in filled:
            add_edge((x, y + 1), (x, y))

    def dir_vec(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return (b[0] - a[0], b[1] - a[1])

    loops: list[list[tuple[int, int]]] = []
    while True:
        start = next((pt for pt in sorted(out_edges) if out_edges[pt]), None)
        if start is None:
            break
        curr = start
        nxt = out_edges[curr].pop(0)
        loop = [curr]
        prev_d = dir_vec(curr, nxt)
        curr = nxt
        while curr != start:
            loop.append(curr)
            cands = out_edges[curr]
            if len(cands) == 1:
                nxt = cands.pop(0)
            else:
                right_d = (-prev_d[1], prev_d[0])
                chosen_idx = next((i for i, c in enumerate(cands) if dir_vec(curr, c) == right_d), 0)
                nxt = cands.pop(chosen_idx)
            prev_d = dir_vec(curr, nxt)
            curr = nxt
        simp = [
            loop[i]
            for i in range(len(loop))
            if (loop[i][0] - loop[(i - 1) % len(loop)][0]) * (loop[(i + 1) % len(loop)][1] - loop[i][1])
            != (loop[i][1] - loop[(i - 1) % len(loop)][1]) * (loop[(i + 1) % len(loop)][0] - loop[i][0])
        ]
        loops.append(simp)

    parts: list[str] = []
    for lp in loops:
        if len(lp) < 4:
            continue
        x0, y0 = lp[0]
        cmds = [f"M{x0} {y0}"]
        cx, cy = x0, y0
        for x, y in lp[1:]:
            cmds.append(f"H{x}" if y == cy else f"V{y}" if x == cx else f"L{x} {y}")
            cx, cy = x, y
        cmds.append("Z")
        parts.append("".join(cmds))
    return "".join(parts)


def compile_grid_to_svg(rows: list[str], size: int = 16) -> str:
    d = grid_to_svg_path(rows, size=size)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 {size} {size}" fill="none">\n'
        f'  <path fill="currentColor" fill-rule="evenodd" d="{d}"/>\n'
        '</svg>\n'
    )


def main() -> int:
    if len(sys.argv) != 3:
        sys.stderr.write("Usage: python3 scripts/pixel_compile.py input_grid.txt output_icon.svg\n")
        return 1
    in_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2])
    raw_lines = [line.strip() for line in in_path.read_text(encoding="utf-8").splitlines() if line.strip() and not line.strip().startswith("#grid")]
    svg = compile_grid_to_svg(raw_lines, size=len(raw_lines))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(svg, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
