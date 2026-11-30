#!/usr/bin/env python3
"""Writes features.txt: every graphics feature a Whaybench theme can use, one line each, from the theme format
(addons/themes/README.md in Whaybench's data folder, written there at each start). Run it again whenever that file changes.
    features.py [README] [OUT]"""
import re, sys, os
here = os.path.dirname(os.path.abspath(__file__))
data = os.environ.get("WHAYBENCH_DATA_DIR") or os.path.join(os.environ.get("XDG_DATA_HOME") or os.path.expanduser("~/.local/share"), "whaybench")
readme = sys.argv[1] if len(sys.argv) > 1 else os.path.join(data, "addons/themes/README.md")
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "..", "reference", "features.md")
text = open(readme, encoding="utf-8").read()
lines, section, in_code, header, tables = [], "", False, [], 0
plain = lambda s: re.sub(r"`([^`]*)`", r"\1", s).strip()
for raw in text.splitlines():
    if raw.startswith("```"):
        in_code = not in_code
        continue
    if in_code:
        # A comment carried on to the next line belongs to the uniform above it.
        more = re.match(r"\s+//\s*(.*)$", raw)
        if more and lines and "//" in lines[-1]:
            lines[-1] += " " + more.group(1)
            continue
        # Shader heads: what a theme shader is handed, uniforms and functions with their comments.
        m = re.match(r"\s*(uniform [^;]+;|(?:vec[234]|float) \w+\([^)]*\);)\s*(?://\s*(.*))?$", raw)
        if m and ("shader" in section or section.startswith("The day")):
            lines.append(f"{section}  {m.group(1)}" + (f"  // {m.group(2)}" if m.group(2) else ""))
        continue
    h = re.match(r"#{2,4} (.*)", raw)
    if h:
        header, tables = [], 0
        title = plain(h.group(1))
        section = title.split(":")[0].strip() if ":" in title else title
        lines.append("")
        lines.append(f"== {title}")
        continue
    hdr = re.match(r"\|\s*Key\s*\|(.*)\|\s*$", raw)
    if hdr:
        header = [c.strip().lower() for c in hdr.group(1).split("|")]
        tables += 1
        continue
    # A table of another kind (markup side by side, not keys) ends what the key rows above were.
    if re.match(r"\|\s*[A-Za-z]", raw) and not raw.startswith("| `") and not re.match(r"\|\s*\|", raw) and not re.match(r"\|[-| ]+\|\s*$", raw):
        header = []
        continue
    # A row of one key, or of several sharing a meaning: | `min`, `max` | ...
    row = re.match(r"\|\s*(`[^`|]+`(?:\s*,\s*`[^`|]+`)*)\s*\|(.*)\|\s*$", raw)
    if row and header:
        cells = dict(zip(header, [plain(c) for c in row.group(2).split("|")]))
        key = "/".join(re.findall(r"`([^`]+)`", row.group(1)))
        # In frame.backdrop_sprites the tables after the first are what its program writes to the table, not theme keys.
        line = f"{section}.{key}" if tables < 2 or section != "frame.backdrop_sprites" else f"table written by the backdrop app: {key}"
        if cells.get("value"): line += f"  [{cells['value']}]"
        line += f"  {cells.get('meaning', '')}"
        if cells.get("default"): line += f"  (default {cells['default']})"
        lines.append(line)
        continue
    same = re.search(r"takes the same keys as `([^`]+)`", raw)
    if same:
        lines.append(f"{section}  the same keys as {same.group(1)}")
    # A key told in a sentence of its own, not in a table: `glass_blur`, in pixels ...
    prose = re.match(r"`([a-z_]+)`(,| \(|:)\s*(.*)", raw)
    if prose and section.startswith("frame"):
        lines.append(f"{section}.{prose.group(1)}  {plain(prose.group(3))}")
        continue
    cont = re.match(r"\|\s*\|\s*`([^`]+)`\s*\|(.*)\|\s*$", raw)  # a value row continuing the key above
    if cont:
        lines.append(f"    = {cont.group(1)}  {plain(cont.group(2).split('|')[0])}")
head = ["Whaybench theme graphics features, all of them, one per line.",
        "Made by scripts/features.py from the theme format (addons/themes/README.md); run it again after a Whaybench update.",
        "Section.key  [range]  meaning  (default). Shader lines: what that shader's head gives the theme's .frag."]
open(out, "w", encoding="utf-8").write("\n".join(head + lines).rstrip() + "\n")
print(out, sum(1 for l in lines if l and not l.startswith("==")), "lines")
