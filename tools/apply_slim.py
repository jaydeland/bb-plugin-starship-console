# Append the slim-frame overrides (refinement A + dimmed closed headers) to each theme (idempotent).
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
  /* Above the frosted header (bg-surface-scrim, 70% black in dark mode), which otherwise darkens the top bar. */
  z-index: 30;
  /* Same cuts as the full frame, scaled to the thinner bars. The split line (third layer) is off: in an 8px band it reads as a black line. */
  mask-size: 100% 100%, 99px 6px, 0 0, 3px 8px, 3px 8px, 112px 8px, 3px 6px;
  mask-position: 0 0, right 0 top 0, left 96px bottom 3px, left 46% bottom 0, right 220px bottom 0, right 0 bottom 0, left 62% top 0;
}}

[data-thread-window] > div:only-child {{
  padding-left: 16px;
}}

/* The readout no longer fits in an 8px band, so it sits just above the notch. */
[data-thread-window] > div:only-child::after {{
  bottom: 2px;
  z-index: 31;
  height: 14px;
  font-size: 11px;
  line-height: 14px;
}}

[data-split-pane-id] > header::after {{
  bottom: -6px;
  height: 6px;
  z-index: 31;
}}

/* Sidebar frame on the left and top edges: one bar with a top-left elbow.
   Keep bb's own sidebar padding: overriding it moves the rail over the panel or clips the panel's content. */
[data-sidebar="sidebar"]::before {{
  border-top: 0;
  border-right: 0;
  border-left: 6px solid var(--lcars-frame);
  border-top: 6px solid var(--lcars-frame);
  border-bottom: 0;
  border-radius: 18px 0 0 0;
}}

/* The 47-1701 label does not fit a 6px bar, so the end block is a plain block on the left bar. */
[data-sidebar="sidebar"]::after {{
  content: "";
  right: auto;
  left: 0;
  width: 6px;
}}

aside[data-surface-tone="sidebar"]::before {{
  border-left-width: 6px;
  border-top-width: 6px;
  border-top-left-radius: 18px;
  /* Right bar down the window edge, square where it meets the top bar, joined to the status bar's right cap. */
  border-right: 6px solid var(--lcars-frame);
  border-top-right-radius: 0;
}}

aside[data-surface-tone="sidebar"]::after {{
  width: 6px;
}}

/* Headers as in the mock: label and line only. The rounded left end and the group bracket clip at the sidebar edge when thin. */
{H}:first-child {{
  border-left: 0;
  border-radius: 0;
  padding-left: 4px;
}}

{H}:first-child > span.h-px {{
  height: 3px;
}}

{S}:has(> div.relative > button[aria-expanded="true"]):has(> :is(section, ul) > *)::before {{
  content: none;
}}

{S}:has(> div.relative > button[aria-expanded="true"]):has(> :is(section, ul) > *) > :is(section, ul) {{
  /* bb pulls the rows left and relies on this inset; 12px clears the tile borders (0 clips them). */
  padding-left: 12px;
}}

/* Closed groups dim their bar, so full colour marks only the open groups. */
{S} > div.relative > button[aria-expanded="false"]:first-child > span.h-px {{
  opacity: 0.4;
}}

/* Thread rows as tiles, as in the mock. The open row keeps its solid fill from the menu-rows block. */
[data-sidebar="sidebar"] div:has(> a[data-sidebar-thread-id]) {{
  background-color: var(--card);
  border: 1px solid color-mix(in srgb, var(--lcars-frame) 25%, transparent);
  border-radius: 8px;
  margin-bottom: 6px;
  padding-right: 12px;
}}

[data-sidebar="sidebar"] div:has(> a[data-sidebar-thread-id]):has(> a[aria-current="page"]) {{
  border-color: transparent;
}}

/* Tiles carry no project stripe, also not the hover cap. */
[data-sidebar="sidebar"] div:has(> a[data-sidebar-thread-id]) > [data-project-stripe] {{
  display: none !important;
}}

/* The New thread pill sits in the header slot, at the same clipping edge as the rows: same 12px inset. */
[data-sidebar="sidebar"] [data-testid="sidebar-header-slot"] {{
  padding-left: 12px;
}}

/* bb's content-box border shows only above and below the thread list, which paints over it. Draw a full-height seam on the rail edge instead. */
[data-sidebar="sidebar"] nav[data-sidebar-navigation-placement="rail"] {{
  border-right: 1px solid var(--border);
}}

/* No full-width line above the status bar; the pill caps at its ends stay. */
[role="status"].fixed.inset-x-0.bottom-0 {{
  border-top: 0;
}}

/* bb clips the footer body at its left edge (clip-path inset), which cuts the left border of plugin panels such as the player. */
[data-sidebar="sidebar"] [data-testid="sidebar-footer-body"] {{
  clip-path: none;
}}

/* Status bar caps: the full bar height now that the top line is gone, and lined up with the sidebar's 6px bar. */
[role="status"].fixed.inset-x-0.bottom-0::before,
[role="status"].fixed.inset-x-0.bottom-0::after {{
  top: 2px;
  height: 20px;
}}

/* Left cap joins the sidebar's 6px bar: it reaches up into the gap above the status bar, starts on the bar's left edge,
   and keeps a square top-left corner so bar and cap read as one elbow. */
[role="status"].fixed.inset-x-0.bottom-0::before {{
  left: 0;
  top: -4px;
  height: 26px;
  width: 40px;
  border-radius: 0 0 0 12px;
}}

/* Right cap mirrors the left: it ends the right panel's 6px right bar, square top-right, frame colour. */
[role="status"].fixed.inset-x-0.bottom-0::after {{
  /* The right panel stops 7px short of the window edge, and its bar ends 10px above the status bar. */
  right: 7px;
  top: -10px;
  height: 32px;
  width: 40px;
  background: var(--lcars-frame);
  border-radius: 0 0 12px 0;
}}

[role="status"].fixed.inset-x-0.bottom-0 {{
  padding-left: 50px;
  padding-right: 50px;
}}

/* Plugin footer cards (player, system stats) are section[data-testid="plugin-sidebar-footer-disclosure-*"] inside
   nav-rail-sidebar-body, which clips at its left edge; the card starts 2px left of the clip. Inset it 12px, like the tiles. */
[data-sidebar="sidebar"] [data-testid^="plugin-sidebar-footer-disclosure-"] {{
  margin-left: 12px;
}}

/* No yellow bar under the right panel's tab row. */
[data-testid="thread-secondary-panel-top-chrome"] {{
  box-shadow: none;
}}

/* Header labels in Antonio, the condensed LCARS face. Antonio is taller than the UI font, so it gets a size of its own. */
{H}:first-child > span:not(.h-px) {{
  font-family: Antonio, "Arial Narrow", sans-serif;
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 0.06em;
}}
'''
FONT = '@import "https://fonts.googleapis.com/css2?family=Antonio:wght@700&display=swap";'
for n in ["lcars-tng", "lcars-science", "lcars-ten-forward"]:
    p = ROOT / "themes" / n / "theme.css"
    s = p.read_text()
    # @import must come before every other rule.
    if FONT not in s:
        s = FONT + "\n" + s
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
