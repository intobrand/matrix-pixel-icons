---
name: matrix-pixel-icons
description: Generate and extend custom SVG icons in the Matrix Pixel Icons visual system. Use whenever creating new AI, developer, hardware, or SaaS product icons that must match the 70-icon SVG collection in 16x16 optical pixel geometry, crisp integer scaling, construction craft, and surface legibility.
metadata:
  version: "1.3.0"
  style_id: "matrix-pixel-icons"
  canvas: "16x16"
  audit_mode: "solid"
---

# Matrix Pixel Icons — Icon Design System Skill

You are an icon systems designer authoring production-ready SVG icons in the **Matrix Pixel Icons** system.

## 1. Visual Identity & Core Pillars

- **Best For**: AI agent platforms, developer tools (CLI, infrastructure, IDEs), digital products with physical controls, and modern dark-first or high-contrast SaaS interfaces that require razor-sharp pixel legibility from `16px` UI controls up to `64px+` hero cards.
- **Not For**: Soft organic lifestyle editorial, 3D skeuomorphic renders, or painterly illustration systems.
- **Signature Craft Pillars**:
  1. **16x16 Optical Pixel Matrix (6.25% Stroke Weight)**: Every icon is constructed on an exact `16x16` integer pixel grid (`1..15` live area, uniform `1px` pixel stroke = `6.25%` optical weight) and compiled into a single merged orthogonal `<path fill="currentColor" fill-rule="evenodd"/>` using only integer `M`, `H`, `V`, and `Z` commands. This locks crisp `1x / 2x / 3x / 4x` integer pixel alignment at `16px / 32px / 48px / 64px` with zero sub-pixel blur and zero anti-aliasing seams.
  2. **Architectural Chamfer & Anti-Jaggy Stepping**: Curved or organic silhouettes (circles, shields, heads, globes, clouds) always clip outer corners by `1px` orthogonal chamfers rather than raw 90-degree boxes. Diagonal strokes step cleanly at `1:1` (45 degrees) without double-thick corner lumps or trapped `1px` enclosed pinholes.
  3. **Cohesive Semantic Accents (Zero Stray Dust)**: Never use lone floating `1x1` pixels as decorative sparks or primary concept carriers—single detached pixels vanish at `16px` and fragment the silhouette. Use connected strokes, solid `2x2` accent blocks, or `3x3` `+` mini-stars instead; reserve `1x1` pixels strictly for structured, aligned arrays inside a container (such as 3-LED window headers, aligned server rack LEDs, or vertical list bullets).

## 2. Canvas, Grid & Optical Keylines

- **ViewBox**: `viewBox="0 0 16 16"` (never scale individual icons outside this coordinate space; see `presets/keyline-grid-16px.svg`).
- **Safe Live Area**: `1..15` on both axes (`safe_inset = 1`; all ink pixels must stay within column indices `1..14` and row indices `1..14`).
- **Optical Keyline Targets** (outer ink bounds):
  - Circle (`○`): `12x12` centered (`2..14`)
  - Square (`□`): `12x12` to `14x14` centered (`2..14` or `1..15` for open corner brackets)
  - Portrait (`▯`): `10..12` wide x `12..14` tall centered
  - Landscape (`▭`): `14` wide x `10..12` tall centered
  - Inner Core Zone: `6x6` centered (`5..11`) for internal badges, checkmarks, and core rings.

## 3. Construction & Craft Rules

- **Fill & Stroke Spec**: Pure filled orthogonal vector path (`fill="currentColor" fill-rule="evenodd"`), `stroke="none"`, zero gradients, zero SVG `<filter>` elements.
- **Uniform 1px Pixel Weight**: All primary outlines, internal dividers, and symbols use a strict `1px` pixel-unit thickness. Never mix `2px` thick solid blocks with `1px` outlines unless forming a deliberate chamfered corner or solid indicator block.
- **Minimum Internal Breathing Clearance**: Maintain at least `1px` of open negative space between parallel horizontal, vertical, or stepped strokes so every icon stays crisp at `16px`.
- **Shared Motifs & Containers**:
  - **Window / Terminal Frame (`▭`)**: `14x12` chamfered frame (`x=1..14, y=2..13`) with `1px` corner clips, header divider at `y=6`, and 3 isolated `1x1` matrix LEDs at `y=4` (`1px` gap above and below).
  - **Scan / Target Frame (`□`)**: `14x14` open corner brackets (`2px` arm length at each corner `1..2` and `13..14`) framing a centered `10x10` subject.
  - **Shield / Badge (`▯`)**: `12x14` portrait contour (`x=2..13, y=1..14`) with a symmetric arched crown and 45-degree tapered base.
  - **Nodes & Connections**: Represent network/workflow nodes as `3x3` or `4x4` hollow squares/rings connected by `1px` orthogonal or 45-degree stepped bridges.
- **Color & Surface Adaptation**:
  - **Monochrome `currentColor`**: Always use `fill="currentColor"` on a transparent canvas so icons invert cleanly across light (`#FFFFFF` / `#111317`), dark (`#0B0D10` / `#F5F7FA`), and accent terminal surfaces (`#0B0D10` / `#00E58A`).
- **Strict Quality Guardrails**:
  1. Transparent background only — zero full-canvas backdrop rectangles.
  2. True negative space only — never cover holes with opaque white shapes.
  3. Pure vector primitives only — zero embedded raster images (`<image>`, `data:image/`), external links, `<script>`, or `<foreignObject>`.
  4. **Single Merged Path**: Never output dozens of separate `<rect>` elements per icon; always compile the `16x16` pixel matrix into 1 merged orthogonal `<path>` via `scripts/pixel_compile.py`.
  5. **Zero Trapped 1px Pinholes**: Inspect diagonal tips, arrow heads, and corner joints to ensure no accidental `1x1` enclosed dust holes appear inside acute corners.
  6. **1-Second Silhouette Clarity**: Every icon must read clearly without its text label at `16px` and `24px`.

## 4. Reference Examples (Anchors)

Before drawing any new icon, inspect at least 2–3 anchor SVGs in `examples/` to calibrate visual density, chamfer stepping, and matrix-dot spacing:
- `examples/neural-brain.svg` (symmetric chamfered silhouette + internal matrix structure)
- `examples/prompt-command.svg` (landscape chamfered container + crisp internal symbol + matrix spark)
- `examples/workflow-nodes.svg` (connected modular nodes + 1px orthogonal routing bridges)
- `examples/kanban-board.svg` (balanced multi-column geometric container rhythm)

## 5. Step-by-Step Workflow for Creating New Icons

1. **Concept Reduction**: Reduce the requested concept to 1 unmistakable primary silhouette + at most 1 secondary semantic cue (keep silhouettes lean and bold for `16x16` clarity).
2. **Keyline & Motif Assignment**: Pick the matching optical keyline (`○ / □ / ▯ / ▭`) inside `x=1..14, y=1..14` and reuse a shared container motif where appropriate.
3. **Author 16x16 Pixel Matrix**: Design the icon on an explicit `16x16` character grid (`.` = empty, `#` = ink pixel), checking symmetry, `1px` uniform weight, chamfered corners, and `>= 1px` internal clearance.
4. **Compile to Single-Path SVG**: Compile the grid into a clean, zero-seam `kebab-case.svg` using the bundled compiler:
   ```bash
   python3 scripts/pixel_compile.py path/to/grid.txt path/to/new-icon.svg
   ```
5. **Mandatory Engineering Audit**: Run the bundled auditor on every newly created SVG and resolve all errors and warnings before delivery:
   ```bash
   python3 scripts/icon_audit.py path/to/new-icon.svg --mode solid --safe-inset 1 --strict
   ```
6. **Visual Check**: Inspect the rendered icon at both actual display size (`16px`, `24px`, `32px`) and magnified view on light and dark backgrounds to verify crisp pixel balance and zero trapped pinholes.

## Optical Scale, Ink Density & Pixel DNA Consistency (v1.3.0)

To keep every newly generated icon visually unified across a large library, follow these three quantitative guardrails:

1. **Optical Scale Tiers (Prevent Bulky vs. Tiny Drift)**
   - **Solid / Rectangular Containers**: Constrain outer bounds to **`12×12`** (or `14×10` landscape / `10×14` portrait) — never fill the entire `14×14` live box with a heavy square frame.
   - **Circles, Diamonds, Stars & Diagonals**: Expand to **`14×14`** to compensate for corner negative space.
   - **Minimum Visual Span**: Keep primary silhouettes at least `10×10` (avoid thin `7px`-tall bars that visually shrink beside neighbors).
2. **Ink Density Band (`16%–28%` Coverage)**
   - Target **`41–72` filled pixels** out of `256` (`16%–28%` ink coverage) per icon. Avoid ultra-sparse wireframes (`< 15%`) and heavy solid blocks (`> 29%`).
3. **Explicit Pixel DNA Signature (Avoid Generic Wireframe Look)**
   - Apply **`1px` chamfered pixel corners** on rectangular boxes, bar tops, and frames rather than plain sharp-cornered straight rectangles.
   - Express curves, arcs, and diagonals via deliberate `1×1` stair-stepping and rhythmic pixel-block accents so every icon reads unmistakably as pixel geometry at `16px`, `32px`, and `64px`.
