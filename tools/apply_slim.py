# Append the slim-frame overrides (refinement A + top-bar shade + dimmed closed headers) to each theme (idempotent).
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
START = "/* ---------- LCARS slim frame ---------- */"
S = '[data-sidebar="sidebar"] section[aria-label]'
H = f'{S} > div.relative > button[aria-expanded]'
block = f'''{START}
/* Refinement A: about half the bar widths, so the frame outlines the content instead of crowding it. */
[data-thread-window]::after {{
  border-left-width: 10px;
  border-top-width: 6px;
  border-bottom-width: 8px;
  border-top-left-radius: 22px;
  border-bottom-left-radius: 24px;
  /* Same seven cuts as the full frame, scaled to the thinner bars. */
  mask-size: 100% 100%, 99px 6px, calc(100% - 96px) 2px, 3px 8px, 3px 8px, 112px 8px, 3px 6px;
  mask-position: 0 0, right 0 top 0, left 96px bottom 3px, left 46% bottom 0, right 220px bottom 0, right 0 bottom 0, left 62% top 0;
}}

[data-thread-window] > div:only-child {{
  padding-left: 16px;
}}

/* The readout no longer fits in an 8px band, so it sits just above the notch. */
[data-thread-window] > div:only-child::after {{
  bottom: 2px;
  height: 14px;
  font-size: 11px;
  line-height: 14px;
}}

[data-split-pane-id] > header::after {{
  bottom: -6px;
  height: 6px;
}}

/* Dark shade over the top bar: darkest at the top edge, gone by the bottom. */
[data-split-pane-id] > header::before {{
  content: "";
  position: absolute;
  left: 0;
  right: 0;
  bottom: -6px;
  height: 6px;
  pointer-events: none;
  z-index: 4;
  background: linear-gradient(180deg, rgba(0, 0, 0, 0.3), rgba(0, 0, 0, 0));
}}

:root.dark [data-split-pane-id] > header::before {{
  background: linear-gradient(180deg, rgba(0, 0, 0, 0.7), rgba(0, 0, 0, 0));
}}

[data-sidebar="sidebar"]::before {{
  border-top-width: 6px;
  border-right-width: 6px;
  border-bottom-width: 6px;
  border-top-right-radius: 18px;
  border-bottom-right-radius: 18px;
}}

aside[data-surface-tone="sidebar"]::before {{
  border-left-width: 6px;
  border-top-width: 6px;
  border-top-left-radius: 18px;
}}

:is([data-sidebar="sidebar"], aside[data-surface-tone="sidebar"])::after {{
  width: 6px;
}}

{H}:first-child {{
  border-left-width: 3px;
}}

{H}:first-child > span.h-px {{
  height: 3px;
}}

{S}:has(> div.relative > button[aria-expanded="true"]):has(> :is(section, ul) > *)::before {{
  border-left-width: 3px;
  border-bottom-width: 2px;
}}

/* Closed groups dim their bar, so full colour marks only the open groups. */
{S} > div.relative > button[aria-expanded="false"]:first-child {{
  border-left-color: color-mix(in srgb, var(--lcars-frame) 40%, transparent);
}}

{S} > div.relative > button[aria-expanded="false"]:first-child > span.h-px {{
  opacity: 0.4;
}}
'''
for n in ["lcars-tng", "lcars-science", "lcars-ten-forward"]:
    p = ROOT / "themes" / n / "theme.css"
    s = p.read_text()
    if START in s:
        head, tail = s.split(START, 1)
        nxt = tail.find("\n/* ---------- ")
        s = head.rstrip("\n") + ("\n\n" + tail[nxt:].strip("\n") if nxt != -1 else "")
    # Insert before the blueprint block, which must stay last (apply_blueprint.py appends it).
    BP = "/* ---------- LCARS blueprint background"
    i = s.find(BP)
    s = s.rstrip("\n") + "\n\n" + block if i == -1 else s[:i].rstrip("\n") + "\n\n" + block + "\n" + s[i:]
    p.write_text(s.rstrip("\n") + "\n")
    print(n)
