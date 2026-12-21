---
name: drawio
description: "Use when creating diagrams, flowcharts, architecture diagrams, ER diagrams, sequence diagrams, class diagrams, network diagrams, mockups, wireframes, .drawio files, or draw.io exports."
---

# Draw.io Diagram

Generate native `.drawio` files. If the user requests PNG, SVG, or PDF, export with embedded XML when the draw.io CLI is available.

## Workflow

1. Plan the layout on a grid before writing any XML (see Plan the Layout), then generate draw.io XML in `mxGraphModel` format.
2. Write a descriptive lowercase hyphenated `.drawio` file in the current project/worktree.
3. If `npx @drawio/postprocess` is already available, run it to improve edge routing. Do not install it.
4. If the user requested `png`, `svg`, or `pdf`, locate the draw.io CLI and export with embedded XML.
5. Render a PNG preview of every diagram (`-f png -s 1.5 -b 10`) and inspect it against the Review Checklist, as a critical designer would rather than only checking that it renders. Fix every hit and render again until a diagram has none. Do not deliver a diagram with a known hit.
6. If export succeeds, keep the exported file. The `.drawio` source may be deleted only when the export embeds the XML.
7. Open the result if appropriate; otherwise print the file path.

When a set of diagrams is needed (for example for a docs site), generate the XML from one small script in a temporary directory with shared styles, so every diagram looks the same and fixes apply to all of them. Prefer draw.io over Mermaid for diagrams in documentation.

## Output Format

- No format mentioned: `name.drawio`
- PNG: `name.drawio.png`
- SVG: `name.drawio.svg`
- PDF: `name.drawio.pdf`

PNG, SVG, and PDF exports should include the diagram XML so the file remains editable in draw.io.

## CLI Locations

- macOS: `/Applications/draw.io.app/Contents/MacOS/draw.io`
- Linux: `drawio` on `PATH`
- WSL2: `/mnt/c/Program Files/draw.io/draw.io.exe`
- Windows: `C:\Program Files\draw.io\draw.io.exe`

Export command:

```bash
drawio -x -f <format> -e -b 10 -o <output> <input.drawio>
```

Useful flags:

- `-x`: export mode
- `-f`: output format
- `-e`: embed diagram XML
- `-o`: output path
- `-b`: border width
- `-t`: transparent background for PNG

## XML Requirements

Every file must include the root cells:

```xml
<mxGraphModel adaptiveColors="auto">
  <root>
    <mxCell id="0"/>
    <mxCell id="1" parent="0"/>
  </root>
</mxGraphModel>
```

Rules:

- Never include XML comments.
- Escape XML attribute values: `&amp;`, `&lt;`, `&gt;`, `&quot;`.
- Use unique `id` values.
- Every edge needs a child `<mxGeometry relative="1" as="geometry"/>`.
- Use native draw.io XML, not Mermaid, when the requested output is `.drawio`.

## Layout and Readability

The diagram must be easy to read at a glance. No line may run through text it does not belong to.

- **Arrow labels sit on their arrow.** Put the label in the edge's `value`, not in a separate text cell beside the line.
- **Pad arrow labels.** Use `labelBackgroundColor=#ffffff` and pad the text with `&nbsp;` on both sides of each line (`&nbsp;line one&nbsp;<br>&nbsp;line two&nbsp;`), so the line stops short of the text. Style keys such as `labelPadding` and `spacing` do not pad edge-label backgrounds.
- **Move a label along its arrow** with the edge's `<mxGeometry x="..." relative="1">` (-1 is the source end, 1 the target end) when the default midpoint lands on a group border, another label, or a box.
- **Keep arrows away from other text.** Route arrows with waypoints around group titles and box labels. If a title is in the way, move it (for example, put a group's title at the bottom with `verticalAlign=bottom`) or reroute the arrow outside the group.
- **Sequence diagrams:** draw each lifeline as separate dashed segments that stop about 4 px before and resume after any message label or note that crosses it, instead of one continuous line. Put message labels just above their arrow, with about 7 px of space.
- **Text size:** at least 12 px for labels and 13 px for box text. Size boxes so text fits with room to spare.
- **Dark mode:** keep `adaptiveColors="auto"` so exported SVGs follow the page's light or dark theme, including label backgrounds.

## Plan the Layout

Most ugly arrows come from boxes in the wrong place, not from bad routing. Decide positions from the arrows first:

1. **List every arrow** (source → target) before placing anything.
2. **Pick one main flow direction**, top to bottom or left to right, and make most arrows follow it. Use the other direction only for side branches.
3. **Put each target next to its source**, in the next row or column, so the arrow is one straight segment. A box with several targets gets them side by side in the next row, each under the part of the source it leaves from.
4. **Order boxes within a row to avoid crossings.** If two arrows cross, swap the boxes they point to.
5. **Snap everything to a grid**: equal box sizes per row, equal gaps (about 40–60 px between boxes, 20 px or more from a box to its group border), and centers aligned in rows and columns.
6. **Fix a bad route by moving boxes, not by adding waypoints.** Waypoints are a last resort for one or two arrows per diagram.

## Review Checklist

Look at the rendered PNG and fix any of these:

- An arrow runs through or touches text it does not belong to: a box label, a group title, another arrow's label.
- An arrow runs along a group border or another line within about 15 px of it, or squeezes through a gap between boxes.
- An arrow has more than two bends, doubles back on itself (U-shape), or takes a long detour when its target could sit closer.
- Two arrows cross, or two arrows share a segment so it is unclear which goes where.
- An arrow enters its target from the far side, or leaves its source from a side that faces away from the target.
- A segment is a tiny stub (under about 15 px) before or after a bend.
- Several arrows crowd one side of a box while other sides are free.
- Rows or columns are misaligned by a few pixels, gaps between boxes are uneven, or a group has a large empty area.
- A label sits on a border, on a bend, or off its arrow.
- Text is cramped against a box edge or wraps into an awkward last word.

If a diagram fails the same point twice, rearrange the boxes instead of tweaking the route again.

## SVG for Websites

- After exporting SVG with `-e`, strip the embedded PNG fallbacks that draw.io adds after each `</foreignObject>`. They multiply file size by 5–10 and are not needed in browsers. The diagram stays editable:

  ```python
  re.sub(r'(</foreignObject>)<image [^>]*?xlink:href="data:image/png;base64,[^"]*"[^>]*/>', r'\1', svg)
  ```

- Docusaurus fails to read the size of large draw.io SVGs from a Markdown image (`![...]()`). Use `import useBaseUrl from '@docusaurus/useBaseUrl';` and `<img src={useBaseUrl('/img/diagrams/<name>.drawio.svg')} alt="..." />`, with alt text that describes what the diagram shows.

For complex style or XML details, fetch the official draw.io XML reference before generating the file: `https://raw.githubusercontent.com/jgraph/drawio-mcp/main/shared/xml-reference.md`.
