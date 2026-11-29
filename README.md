# emmy · v0.6

A local-first, visual maths lesson builder. Built for a Mac and Chrome, with a Python/FastAPI backend and plain HTML, CSS and JavaScript. No Node dependencies, no API key, no cloud service required.

## Upgrade from earlier versions (keep your lessons!)

Stop the old server. Save/export your current project first. Unzip this version into its own folder. If you have existing lessons, copy the entire `data` folder from your old project into the new `emmy-v06` folder **before** starting the new server. Keep the original folder as a backup. Version 0.6 reads earlier projects including v0.5. Do not open projects using new diagram types in v0.1. Alternatively, import an exported `.maths.json` via Library. No new Python dependencies are required.

## What's new in v0.6 — version clarity and rotating solids

- **New local address:** http://127.0.0.1:8006. Both bundled Mac launchers use this port; manual startup must include `--port 8006`. The new address separates this build from older servers at port 8000. Open the launcher in the new project directory (replace the old Dock shortcut). The header visibly says **emmy** and **v0.6**, with no tagline or trailing full stop. The HTML is served with `Cache-Control: no-store`, and the stylesheet and scripts have versioned URLs. Visit `/api/version` on the new address to verify the Python server.
- **Modelling space:** existing saved diagrams retain their positions. Select the diagram, then **Leave working space →** in Properties to move it to the left. New I do, We do and Whiteboards figures and new paired model figures reserve space automatically. The built-in example has also been updated for new projects.
- **Rotating solids:** cuboid, triangular prism, cylinder, cone and sphere now render from mathematical 3D coordinates with orthographic projection. Select a solid and use the two 3D view sliders to turn and tilt it; the optional Hidden edges checkbox reveals dashed rear edges. The view is stored with the diagram. Magic Duplicate supports changing only 3D turn or tilt; dimensions and stored answers stay constant. In Teach mode, select **Rotate 3D** and drag a solid, then select Pen to resume writing. These live rotations are temporary for the teaching session, not saved to the project. They do not erase ink, but existing handwriting does not rotate with the solid. PowerPoint/PDF export uses the planned editor orientation and remains static. The render is orthographic SVG, not a general-purpose CAD tool; near edge-on angles can hide or crowd dimension labels. Inspect each orientation before teaching.
- No new dependencies. Backend and prior JS tests passed; isolated Chromium (simulated API) tested brand/version, left-hand layout, turn controls, rotation-only duplication with unchanged answers, live dragging, ink and PNG export, plus 150 combinations of solid/angles. Native Mac launcher, actual classroom touchscreen and full browser-to-server testing remain outstanding.

## What's new in v0.5 — working space

- New diagrams in I do, We do and Whiteboards slides use the left 58% of the content panel; in paired slides the model diagram uses the left 72% of its panel while the pupil diagram retains the full width. This applies to manual insertion and Generate examples. Do Now grids and other activity defaults are unchanged. Existing slides retain their saved positions and alignment. The right remains blank unless you add other content; scaffolds retain their existing below-figure placement.
- Select a diagram, then **Leave working space →** to fit it to the left side without crossing nearby content, or **Fit to full panel** to restore a large centred figure. The fitting operation may refuse if other blocks obstruct the region; drag or resize manually instead. Existing custom template content regions are unchanged.
- **Blank board** in Teach mode (keyboard B) opens a separate temporary whiteboard, with the pen automatically selected. Tap Back to slide to restore the slide and its ink. The timer keeps running. The board is separate for each slide, remains during this teaching session, and is not saved/exported. Navigation returns to normal slide view. Hide remains an attention mode.
- No new dependencies or changes to existing lesson data format; lower-case Mac launchers included.
- Tests: backend and all existing JS regression checks passed, plus new modelling width and scratch ink checks. Isolated Chromium (mocked API) passed manual rotation, Magic Duplicate, PNG rendering, working-space controls, drawing on and clearing separate scratch ink, and all 27 figure bounds. Full browser-to-server and Mac/interactive-whiteboard hardware testing remain outstanding.
- GitHub Pages cannot run FastAPI. Use local emmy for editing this week and keep PowerPoint/PDF backups for school. For hosting, either deploy the backend privately with authentication or build a separate browser-only version. Do not publish school resources/templates or saved lessons to a public repository or site.

## What's new in v0.4 — classroom readability

- Clean redrawn mini-whiteboard badge on both the standalone Whiteboards and paired We do / You do school templates. Custom uploaded templates stay unchanged.
- Diagrams are fitted to their actual SVG geometry and labels, rather than a fixed canvas with unused margins. New diagrams use larger blocks; generated mini-whiteboard slides without scaffolds devote most of the available space to the figure. All 27 figure types benefit from tight fitting. Existing block positions are not automatically changed; select a diagram and click **Fit to available space** to enlarge it without crossing nearby blocks, or resize manually. Check especially crowded slides and four-question grids.
- Select a planar geometry diagram in Properties to rotate it by ±90° or enter a custom angle in degrees. Labels stay horizontal; a thin white outline helps their legibility. Rotation is visual only: measurements and answers do not change. Graphs, statistics, probability diagrams and schematic 3D solids do not rotate. Some orientations or dense labels may still need manual positioning/resizing; this is not a full label collision solver.
- Magic Duplicate now supports **Rotation (degrees only)**, with a default 45° increment, as well as editable shape offsets. Choose a figure and number of new slides. Existing model examples, annotations during live duplication, and answer visibility work as before. Rotation-only duplication retains the exact stored answer. The resulting slides retain their chosen rotation in the project and exports.
- Lowercase **emmy** throughout the current interface, no tagline. Updated lowercase Mac launchers are bundled in this version. No new Python dependencies or changes to lesson schema.
- Testing: backend and previous JavaScript regression checks passed; isolated Chromium tests passed for rotation, upright labels, rotation-only duplication, PNG render, Teach mode and bounds across all 27 figures. Full browser-to-server and Mac/whiteboard hardware testing are still outstanding.

### One-click Mac launch

After the one-time virtual environment and dependency installation below, double-click `emmy.app` inside this project folder. It starts the server and opens Chrome (or your default browser). Double-click `Stop emmy.app` to stop the launcher-managed server. Stop the previous version first, and replace any old Dock shortcut with the new one. The launchers are unsigned; macOS may require per-app approval in Privacy & Security. Keep both apps in this folder so they find the correct project. The original launcher configuration location is preserved for compatibility.

## What's new in v0.3.1 — meet emmy

A branding-only update, named in honour of mathematician Emmy Noether: lowercase wordmark, amethyst e-and-sparkle icon, browser favicon and updated application text. All lesson schemas, settings keys, data directory and export formats are unchanged. The existing `MATHS_STUDIO_DATA` environment variable remains supported. No new features or dependencies.

## What's new in v0.3 — responsive teaching

- **Live Magic Duplicate**: in Teach mode, tap ✦ Another example. Newly generated topic sequences retain their recipe metadata, so the button can create the next of eight controlled variants, including text-only algebra and number questions. On paired slides only the pupil question changes; the model, its layout and ink drawn entirely on the left half are retained. A fresh slide is inserted after the current slide, autosaved in the lesson and uses the original timer preset. The old slide is not overwritten. New variations cycle after eight. An edited question, changed diagram or missing/edited answer disables recipe-based live generation; arbitrary text, screenshots, multi-question Do Now grids and misconception slides are not live-generated. Some older geometry slides with a recognised question and linked answer (including the original demo) can vary a valid diagram parameter; older text-only slides must be regenerated using Generate examples. Review the new question before using it. Annotations remain session-only.
- **Misconception generator**: select ◇ Misconceptions in the editor. Choose one of 15 specific misconceptions, eight numerical variants, Spot the mistake or three-option diagnostic multiple choice, and a timer. The preview shows the correct answer and reasoning privately; the inserted mini-whiteboard slide hides the solution until Reveal answers. Teacher notes identify the targeted error. The position of the correct multiple-choice option rotates by variant. These are curated deterministic recipes, not AI; they cover selected misconceptions, not all GCSE topics. Spot-the-mistake shows a plausible incorrect answer rather than a complete erroneous worked solution. Check questions and distractors before use.
- The previous 27 figures, 37 topic generators, perimeter timer, template manager, exports and local saving remain. No new dependencies. The app is now named emmy.
- Testing: pure JavaScript tests for all prior figure/topic recipes, 120 misconception variants in both layouts, 37 live topic variations, legacy trapezium variation, answer hiding and edited-question guard. FastAPI backend tests passed. Isolated Chromium UI test with a simulated backend passed for live example insertion, model ink retention, reveal, diagnostic slides and simulated save. Full browser-to-real-server testing and interactive whiteboard hardware testing remain outstanding.

## What's new in v0.2

- **27 figure types**: the original eight, plus cuboid, cylinder, cone, sphere, triangular prism, right-angled triangle, angles on a straight line, bar chart, pie chart, histogram (unequal class widths), box plot, scatter graph, cumulative frequency, frequency polygon, probability tree, two-set Venn diagram, straight-line graph, quadratic graph and fraction bar. Click Diagram to see the visual picker. Change numeric parameters in Properties. The solids are schematic, not 3D models or nets; the statistical figures have fixed category/class structures and editable numeric values, not arbitrary data import. Graphs have fixed x domains and auto-fit y axes; graph scales need checking if comparing different examples. Calculated diagram answers have a defined meaning (e.g. volume, IQR, total frequency), not every possible question.
- **37 topic generators** across number, algebra, geometry and statistics/probability. Click Generate examples, pick a topic, choose a sequence, preview answers, set scaffold/timing options and insert. The generator has eight controlled variants per topic; starting variant is bounded by the requested count. Pair mode gives an I do followed by repeated model/changing pupil questions. Mini-whiteboard and single slides are also available; four-question grids use a single topic for now. Generated algebra and number questions are editable plain text; LaTeX blocks are still available separately. Answers are hidden in Teach mode, editable in the editor. Diagram-derived answers follow their linked diagram's parameters, but manually edited question wording or text-only questions do not automatically recalculate. Inspect every question before teaching.
- **Perimeter timer**: begins at the top centre, fills clockwise around the slide, changes from purple to amber to red and pulses green at completion (unless reduced motion is enabled). The numeric countdown appears in the teaching toolbar, so it does not cover a question. Original sound preferences, pause/resume and +30 seconds remain. The timer survives answer reveals/ink updates and resets on slide navigation. The progress frame is not included in exports.
- **Undo ink** in Teach mode; corrected nested SVG sizing in editor, thumbnails and presentation; deleting a diagram now removes its linked answer; changing shape refreshes linked answers. Magic Duplicate requires a valid configurable diagram; use Generate examples for algebra and other text-based questions.

## Start on your Mac

1. Unzip the downloaded archive. Keep the new `emmy-v06` directory separate from your original prototype.
2. Stop the old server with Control-C. Open Terminal in the new folder (or use VS Code's Terminal after opening the folder).
3. Run these commands, one line at a time:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8006
```

4. Open http://127.0.0.1:8006 in Chrome. You should see an example trapezium lesson. To stop the server, press Control-C. To restart later, activate `.venv` and run the last command again. Python 3.10+ recommended (3.11 or 3.12 ideal).

If port 8006 is already in use, stop the previous v0.6 server first, or run manually on another free port. If Python installs fail on a very new Python version, try Python 3.12. No `npm install` required.

## Try the MVP

- **Slides**: select a thumbnail; use + Add slide to choose an activity, Duplicate to copy, arrows to reorder, Delete to remove. Eleven backgrounds from your actual Co-op template are included. A Do Now uses the original column-first question numbering (1 top left, 2 bottom left, 3 top right, 4 bottom right).
- **Content**: select a destination panel in Properties. Text, Maths, Diagram, Steps and Paste add automatically positioned blocks. Select a block in the list or preview to edit it. Drag the block to move it; drag the purple lower-right handle to resize. Numeric position and size overrides are available. Layout is a simple stacked layout, not a full collision-solving engine; when a panel fills, reposition or resize the blocks.
- **Maths**: add a Maths block, enter one LaTeX expression such as `\frac{1}{2}(a+b)h`, then click Render equation. The source stays in the project. Common GCSE notation is supported by offline Matplotlib MathText; full LaTeX environments and arbitrary macros are not supported. Put prose in separate Text blocks.
- **Diagrams**: choose rectangle, triangle, parallelogram, trapezium, circle, sector, number line or coordinate grid; edit the dimensions, units and style. For area diagrams, add a hidden answer linked to the diagram. Read and check generated questions before teaching. Diagrams use a consistent scale within each shape, but auto-fit means scale may change across examples. Slanted distractors are rounded. Graph grids do not yet plot functions.
- **Magic Duplicate**: select the example We do / You do slide and click the purple button. It defaults to the right-side diagram and varies one dimension while preserving the rest. The default trapezium parameter is height. Enter an increment and number of variations; linked answers update. It does not rewrite arbitrary text, LaTeX or screenshots yet. A variation that creates invalid geometry is rejected. For free-form equations, ordinary Duplicate then edit is the fallback.
- **Clipboard**: take a macOS screenshot with Control-Shift-Command-4 (or use a PDF viewer's copy image function). Choose a panel and paste with Command-V. Paste image can request browser clipboard access; if it is blocked, use keyboard paste or Upload. Images are scaled to fit without distortion. Do not include pupil information.
- **Teach**: start at the selected slide. Use arrow keys or buttons to navigate, Fullscreen (⛶), Pen, Eraser, Clear, Hide and Reveal answers. Annotations persist while navigating within one teaching session, not after exiting. They are not included in exports. Use the timer buttons or custom seconds. The perimeter fills clockwise and plays a short original jingle on completion. Pause, resume, stop and +30 seconds work in presentation mode. A preset timer in Properties starts automatically when entering that slide. Navigation cancels the previous timer. Settings lets you choose colour, jingle and volume. Sound requires an interaction with the page and school audio policies may block it.
- **Save**: changes are autosaved in the local `data/` folder. Save forces a save. Library lets you create/open lessons and export/import editable `.maths.json` projects. Back up the data folder and/or export projects. Opening another lesson resets selection. Only one browser tab should edit a lesson at a time.
- **Templates**: replace backgrounds by activity using blank PNG, JPG, PDF or PPTX. Importing PPTX slides/layouts needs LibreOffice (free; installed separately on Mac). Page/layout numbers are 1-based. The Co-op backgrounds are pre-rendered so LibreOffice is not required to start. The custom image is stretched to 16:9; the app uses default content regions, so manual adjustment may be needed. Templates are embedded in a project and new projects inherit the current set. The imported background is fixed, not an editable slide master.
- **Export**: choose PowerPoint or PDF. The renderer uses the on-screen slide at 1920×1080, optionally including hidden answers. PPTX contains one full-slide image per page and editable speaker notes; it is not a native editable PowerPoint layout. PDF contains raster slide pages. Timer, ink and interactions stay in Teach mode. Keep the editable JSON project to revise slides. Export limit is 200 slides; large image-heavy lessons may need splitting.

## Source map

- `main.py`: API, project persistence, equation rendering, template conversion, export.
- `static/index.html`: interface structure.
- `static/teaching.js`: curated misconception recipes and diagnostic options.
- `static/style.css`: amethyst design and responsive layout; theme CSS variables.
- `static/toolkit.js`: extra mathematical figures, parameter validation, answers, and topic recipes. Add future topics here.
- `static/app.js`: lesson data model, SVG layout/diagram rendering, slide editor, timer, ink and exports.
- `static/templates/`: school-specific fixed slide backgrounds rendered from the provided PowerPoint (layouts 10, 11, 13, 14, 6, 20, 18, 15, 17, 24 and 1, one-based).
- `tests/`: backend and pure JavaScript checks. To run: `python -m pip install httpx`, `python tests/backend.py`, `node tests/logic.cjs`.

## Before using in a real lesson

This is a prototype, not a production product. Backend API tests and pure JS logic checks passed in the build environment, including actual PPTX layout import. v0.2 passed pure JavaScript checks for all 27 figure types and all eight variants of each of 37 topics, including four slide formats. An isolated Chromium test with a mocked API exercised the figure picker, topic generation, teach mode, timer and reveal controls. Full browser-to-server testing remains blocked by managed URL restrictions. Clipboard, sound, fullscreen, drag, whiteboard touch input, complete persistence and browser-to-export flow still need hands-on testing on your Mac. Test a whole lesson, export a backup, and test on a school interactive whiteboard before relying on it in class.

## Future hosting

The app is a web app but runs locally for now. **Do not expose this version publicly or bind it to a public network.** It has no login or tenant isolation, and anyone with access to the server could access the stored projects. Before deploying: add authentication (school-approved Google sign-in if allowed), per-user access controls, HTTPS, upload/request limits and isolation, persistent storage/backups, and review permissions for school-owned material. The school templates remain in this personal package; do not commit them to a public repo. Use private storage. A shared hosted deployment and native PPTX exports are later milestones.
