---
name: figma-tidy-up
description: >-
  Accepts a Figma FRAME or SECTION URL and restructures it into a clean auto-layout hierarchy
  (semantic layer names, 4px-grid spacing, proper nesting) while preserving the original look. Infers
  semantic groups from screenshot + layer data, detects horizontal clusters via a gap-based heuristic,
  and rebuilds the tree section by section with before/after screenshot verification. Reports (but
  does not bind) existing variables/styles, suggesting figma-tokenize as a follow-up. Use when a
  designer hands off a frame with no auto layout (manual positioning, generic layer names,
  inconsistent spacing) and the user wants it cleaned up before implementation. Triggers:
  "このFigmaぐちゃぐちゃだから整理して", "auto layoutを当てて", "レイアウトを整えて", "デザイナーに聞けないから自分で整理したい", "tidy up this
  frame", "add auto layout structure", "this frame is a mess, organize it". For layer renaming only,
  use figma-layer-rename; for binding values to variables, use figma-tokenize. Component and
  component-set URLs are not supported.
---

# Figma Tidy Up

**Ver:** ver.202609260859 (Muse edition)

Restructure the Figma FRAME or SECTION URL the user provides into a well-organized, auto-layout-based hierarchy — clean layer names, normalized spacing, proper nesting — while preserving the original visual appearance.

**Output language:** Respond in the same language the user is using in this conversation.

**Environment note (Muse edition):** This skill runs through the Figma connector. Tools are called via the connector CLI (`/opt/hatch/bin/figma call-tool --name <tool> --arguments-json '<JSON>'`); the skill text refers to them by their short names (`get_metadata`, `get_screenshot`, `get_variable_defs`, `use_figma`). It ports the logic of the Figma-native `tidy-up` skill (which runs inside Figma's own agent environment) to this connector-based environment — the Plugin API code inside `use_figma` calls is the same, only the surrounding tool names differ. Every `use_figma` call is a write and asks the user to approve it in Muse — another reason to keep each call scoped to one section, as Step 6 prescribes. The `figma-use` guide is fetched via `get_figma_skill` (`skill://figma/figma-use/SKILL.md`) and passed as `skillNames: "figma-use"` on mutating calls.

**Why this exists / who runs it:** The Figma-native version of this skill is meant to be run by the designer, inside Figma. This version exists for the case where the person who needs the frame tidied doesn't have that option — typically an engineer who was handed a rough Figma frame and either doesn't have edit access worked out with the designer yet, or the designer isn't available to run it themselves. Because this skill **writes to the Figma file** (not just reads), confirm the user actually has edit permission on the target file before starting — if `use_figma` fails with a permission-related error in Step 5, stop and tell the user to request edit access rather than retrying.

**Recommend a backup before the first write.** The Figma-native version of this workflow runs with a human watching the canvas live, who can Cmd+Z the instant something looks wrong. This version typically doesn't have that — the engineer running it is often not watching the canvas in real time while it executes, which is exactly the scenario this skill exists for (see above). A mistake made mid-run can go unnoticed until well past the point where an in-session undo would still reach it. Before the first `use_figma` write, suggest the user duplicate the file (Figma's own Duplicate command) or confirm they can reach version history to roll back to before this run.

**Skip this prompt if the invocation brief includes `Orchestrated from`.** That means an orchestrator (e.g. `figma-optimize`) already confirmed a backup once before invoking any of its sub-skills — asking again here would repeat the identical prompt once per task in the pipeline.

## Scope

**Target node types:** FRAME or SECTION only.

- If the URL points to a `COMPONENT` or `COMPONENT_SET`, don't proceed — tell the user this skill doesn't support component/component-set URLs.
- Any other node type: ask the user for a frame or section URL.

**What this skill does:** restructures manually-positioned content into an auto-layout hierarchy, normalizes spacing to a 4px grid, renames layers to semantic kebab-case names, and reports (without binding) any existing variables/styles.

**What this skill does NOT do:** bind colors/sizes to variables (that's `figma-tokenize`), or touch visual appearance beyond what auto-layout conversion requires (colors, fonts, and image content are preserved exactly).

---

## Step 1: Resolve the target node

Extract from the URL the user provides: `figma.com/design/:fileKey/...?node-id=X-Y` → `fileKey` and `nodeId` (convert `X-Y` to `X:Y`).

If extraction fails, ask the user for a valid Figma URL.

---

## Step 2: Fetch metadata and check scope

Call `get_metadata` for the target node.

- `FRAME` or `SECTION` → continue
- `COMPONENT` or `COMPONENT_SET` → stop and tell the user component/component-set URLs aren't supported
- anything else → ask for a valid frame or section URL

---

## Step 3: Capture the "Before" snapshot (keep it lightweight)

**Before making ANY changes, capture just enough to guide the restructure.**

- Call `get_screenshot` on the target node — this is the **reference image** for all later verification.
- From the Step 2 `get_metadata` result, record only the **top-level children** (direct children of the target frame): each child's `id`, `name`, `type`, `x`, `y`, `width`, `height`.
- If the frame is small (fewer than ~20 total descendants), the full tree from `get_metadata` is fine to keep — but for larger frames, don't traverse deeper than top-level children here. Section internals get inspected when that section is processed in Step 6.

---

## Step 4: Check for existing variables and styles

Call `get_variable_defs` on the target node.

**This skill does NOT bind variables.** It only checks and reports their presence. If variables or styles are found, mention them in the final report (Step 9) and suggest the user run `figma-tokenize` afterward.

---

## Step 5: Announce the plan and prepare the root frame

Briefly announce to the user:

- The number of sections identified (top-level children from Step 3) and their names.
- **If the frame has 5+ top-level sections:** tell the user this will take a moment, since sections are processed sequentially.
- The processing order (e.g., "header → hero → featured-products → brand-story → newsletter → footer").

**Before writing anything, load the `figma-use` guide** — mandatory before any `use_figma` call (see the environment note for how guides are fetched in Muse).

This skill's own restructuring work (height/width sizing-mode juggling, auto-layout FILL/HUG chains, absolute-positioned overlays) is exactly the territory that `references/known-pitfalls.md` (in this skill's folder) covers. It holds field notes on `use_figma` failures — many of them silent. Don't read it up front; whenever a result looks wrong during Step 6, check its symptom table and open only the matching Rule. The Rule numbers cited below refer to that file.

**Then, in the first `use_figma` call, convert the root frame to VERTICAL auto layout before processing any child sections.** This is critical because child sections need an auto-layout parent to accept `layoutSizingHorizontal = 'FILL'`. Set:

- `layoutMode = 'VERTICAL'`
- `primaryAxisSizingMode = 'AUTO'` (HUG)
- `counterAxisSizingMode = 'FIXED'`
- `itemSpacing = 0`
- All padding to 0
- Preserve the root's existing width with `resize()`

This ensures the root is ready before any child section tries to set FILL sizing.

---

## Step 6: Process section by section (inspect → rebuild → verify)

**This is the core of the skill. Process each section in its own `use_figma` call.**

For each section (header, then hero, then featured-products…):

1. **Inspect** the section's internal children (positions, sizes, types, text content) at the start of the script.
2. **Analyze horizontal grouping** — for any horizontal row of elements, apply the Horizontal Grouping Heuristic (below) to determine the correct cluster structure before creating sub-frames.
3. **Create** structural sub-frames as needed and move children into them via `appendChild`.
4. **Apply** auto layout, padding, and itemSpacing based on the observed spacing (normalized per the Spacing Normalization Rules below).
5. **Rename** all nodes within the section to meaningful kebab-case names (see Layer Naming below).
6. **Set `layoutSizingHorizontal = 'FILL'`** on the section frame itself (safe because the root is already auto-layout from Step 5).
7. **Take a screenshot of the processed section** with `get_screenshot` (or an inline `await sectionNode.screenshot()` per Rule 15's caveat in `references/known-pitfalls.md` about inline captures after TEXT mutations — prefer a separate `get_screenshot` call if the section had text edits).

**After each section's call completes, compare the section screenshot against the corresponding region in the "Before" screenshot from Step 3.** Check:

- Is the element arrangement correct? (e.g. logo left, nav+cart right — not nav floating in the center)
- Are spacing proportions preserved?
- Are elements the right size?

**If the section looks wrong, fix it immediately** with a follow-up `use_figma` call before moving to the next section. Do not defer fixes to Step 9 — catching errors early prevents them from compounding.

**You may batch 2–3 small/simple sections into one `use_figma` call** (e.g. a divider and a short footer together), but never try to process all sections in a single call for large frames.

**After verifying a section is correct, proceed immediately to the next section** — don't pause to summarize. Save summaries for Step 9.

**Critical rules:**

- **Load all fonts first**, in the very first processing call — use `getStyledTextSegments(['fontName'])` to discover them across the entire root frame, then `figma.loadFontAsync()` for each. Don't re-discover fonts in subsequent calls.
- **Never `remove()` existing content nodes** — move them with `appendChild`.
- For rectangles used as backgrounds, transfer their fill color to the parent frame's `fills` property, then delete the rectangle.
- For "rectangle + text" button patterns, merge into a single frame with padding and CENTER alignment.
- Set `layoutSizingHorizontal = 'FILL'` on child frames **after** `appendChild`.
- `resize()` resets sizing modes to FIXED — always call `resize()` first, then set sizing modes (see Rule 1/3 in `references/known-pitfalls.md`).
- **Enabling `layoutMode` on a frame that was previously `NONE` immediately reflows it to a HUG-based size, before you get a chance to set sizing modes.** This is a variant of the resize/sizing-mode trap above, specific to converting an *existing* frame (as opposed to building a new node from scratch): the moment `layoutMode = 'HORIZONTAL'`/`'VERTICAL'` is assigned, Figma recalculates the frame's dimensions to hug its current children. If the next line sets `primaryAxisSizingMode = 'FIXED'` without first calling `resize()` back to the original dimensions, `FIXED` locks in the already-shrunk HUG size — not the frame's original size. Correct order: set `layoutMode` → `resize(originalWidth, originalHeight)` → then set `primaryAxisSizingMode`/`counterAxisSizingMode = 'FIXED'`. Verified in a real run: a 255×53px button frame silently shrank to 96px wide this way.
- Every `use_figma` call in this step must also honor the wrapper-frame fill rule (Rule 9 in `references/known-pitfalls.md` — clear `fills = []` on any frame created purely to group/position children) and the HUG-parent/FILL-child circular-reference trap (Rule 5 in the same file).

---

## Horizontal Grouping Heuristic

**When arranging elements in a horizontal row, analyze their x positions to detect spatial clusters before choosing an auto layout strategy.** Applies to any horizontal arrangement — headers, footers, toolbars, split layouts, or any row of elements.

**How to detect clusters:**

1. Sort all sibling elements by their x position (left edge).
2. For each consecutive pair, compute the gap: `gap = next.x - (current.x + current.width)`.
3. Identify **large gaps** — gaps significantly larger (2× or more) than the typical gap between neighboring elements in the same row.
4. Large gaps are cluster boundaries — elements on each side of a large gap belong to different clusters.

**Example:** In a 1440px-wide header:

- Logo at x:80 (w:89), Sub-logo at x:177 (w:31) → gap: 8px
- Nav "Products" at x:974 (w:57), "About" at x:1070 (w:38), "News" at x:1222 (w:35) → gaps: 39px, 114px
- Cart icon at x:1318 (w:18), Count at x:1342 (w:18) → gap: 6px
- **Large gap** between Sub-logo (ends at x:208) and Products (starts at x:974) = **766px** → cluster boundary

This produces two clusters: `[Logo, Sub-logo]` and `[Products, About, News, Cart, Count]`.

**How to structure clusters:**

- **2 clusters (left + right):** Wrap each cluster in a group frame. Set the parent to HORIZONTAL with `primaryAxisAlignItems = 'SPACE_BETWEEN'`. This pushes the left cluster to the left edge and the right cluster to the right edge.
- **3 clusters (left + center + right):** Same as above — three group frames with SPACE_BETWEEN distributes them evenly.
- **1 cluster (all elements close together):** No sub-grouping needed by cluster. Just arrange elements in a single horizontal auto-layout frame.

**Within each cluster**, further sub-group elements that are semantically related (e.g. nav links together, icon + badge together) using tighter spacing.

**Important:** Always verify the result against the Before screenshot. The cluster detection is a heuristic — if the visual result doesn't match, adjust the grouping.

---

## Spacing Normalization Rules

**What to preserve vs. what to correct:**

**PRESERVE (macro-level spacing) — derive padding/itemSpacing from these:**

- Gaps between major sections (header → hero → card grid → footer)
- Padding within sections (content inset from section edges)
- Gaps between sibling groups (e.g. space between card row and section title)
- Overall proportions and visual rhythm of the page

**CORRECT (micro-level misalignment) — let auto layout fix these:**

- Off-center text in buttons (e.g. left 68px / right 32px → auto layout CENTER alignment fixes this automatically)
- Inconsistent left-edge alignment of elements within a card or section (e.g. title at x:36, description at x:28, price at x:28 → uniform padding corrects this)
- Slightly misaligned Y positions of sibling cards (e.g. Y 358, 360, 362 → auto layout row alignment fixes this)
- Asymmetric padding that is clearly unintentional (e.g. left 23px / right 25px → normalize to 24px)

**Inferring alignment intent from position:**

- Default to CENTER alignment — most elements in loosely built designs are intended to be centered.
- Use MIN (left-align) or MAX (right-align) only when the element's position is **clearly biased** to one side — e.g. left margin is less than 30% of right margin, or vice versa.
- When in doubt, choose CENTER.

**Rule of thumb:** if the spacing variation looks like someone carefully placed it (consistent across sections, specific proportions), preserve it. If it looks like someone roughly dragged elements into position, correct it.

**Normalization rules for preserved spacing:**

- Round to the nearest multiple of 4 (4, 8, 12, 16, 20, 24, 32, 40, 48…)
- Preserve clearly intentional values (e.g. exactly 15px or 30px)
- **Never default padding or itemSpacing to 0** unless elements are truly flush against the frame edge or touching each other with no gap

---

## Layer Naming

Give every node a meaningful kebab-case name during Step 6:

- `Rectangle 1` → role-based name (`header`, `card-background`, etc.)
- `Text 3` → content-based name (`hero-title`, `nav-about`, `price`, etc.)
- `Frame 1` → section name (`hero-section`, `menu-section`, etc.)

---

## Step 7: Clean up dividers and orphaned nodes

After all sections are processed, if there are standalone divider lines (LINE nodes as direct children of the root), replace them with properly structured auto-layout wrapper frames containing a line that fills the available width with appropriate horizontal padding (matching the content padding of adjacent sections, typically 80px).

---

## Step 8: Important edge cases

- If intentional absolute positioning is suspected (decorative overlaps, etc.), ask the user before restructuring — don't silently flatten it into auto layout. If confirmed intentional, use Rule 17's pattern from `references/known-pitfalls.md` (auto-layout parent + `layoutPositioning = 'ABSOLUTE'` child + constraints), not a `layoutMode: 'NONE'` container.
- For very large targets (many pages or deeply nested components), suggest incremental restructuring at the component or section level rather than the whole frame in one pass.

---

## Step 9: Final verification (mandatory — do not skip)

**Never report completion without running this verification.**

1. Call `get_screenshot` on the entire restructured root frame.
2. **Compare with the "Before" screenshot from Step 3** — do a final holistic check:
   - Is the overall frame height roughly the same?
   - Do all sections flow correctly together?
   - Are divider lines in the right positions?
3. **If any remaining issues are found:** fix them with a targeted `use_figma` call, take another screenshot, and re-verify.
4. Run the Rule 2 numeric check from `references/known-pitfalls.md` (height/sizing-mode audit across all top-level sections) as an additional pass beyond the visual comparison.
5. Output the final layer tree.
6. If variables/styles were found in Step 4, remind the user they can run `figma-tokenize` afterward to bind them.

---

## Error handling

- If `fileKey`/`nodeId` cannot be parsed: ask for a valid URL.
- If the node is a `COMPONENT` or `COMPONENT_SET`: tell the user this isn't supported.
- If the node is neither FRAME/SECTION nor COMPONENT/COMPONENT_SET: ask for a valid frame or section URL.
- If `get_metadata` or `get_variable_defs` returns an error: report it and ask the user to verify Figma file access.
- If `use_figma` fails with a permission-related error: stop and tell the user to request edit access to the file rather than retrying.
- If `use_figma` fails for another reason during a section's processing: report the failure inline, read the error per `figma-use`'s error-recovery rules, and retry that section before moving on — don't silently skip a broken section.
- If a node ID is no longer found mid-run (e.g. deleted between the Before snapshot and processing): skip it and note "Node not found" in the final report.
