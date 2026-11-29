# emmy · v0.7 web

A browser-only edition of emmy v0.6 for static hosting, including GitHub Pages. No Python, Node build step, account, API, database or third-party CDN. The school-specific template images are **not** included in this publishable directory. The default backgrounds are generic and original.

## Publish with GitHub Pages

1. Unzip `emmy-web.zip`. Create a new public repository called `emmy` on https://github.com/new (or a different name if you prefer).
2. Upload **the contents** of the `emmy-web` folder to the repository root, including the `templates` and `vendor` directories and `.nojekyll`. `index.html` should be in the root, not inside an extra folder. On macOS, Cmd+Shift+. toggles hidden files in Finder. Alternatively, add an empty `.nojekyll` file using GitHub's Create new file option.
3. Commit the files to `main`. Open Settings → Pages. Under Build and deployment, choose Deploy from a branch, select `main` and `/(root)`, and Save. GitHub will display the published address once deployment succeeds, typically `https://YOUR-USERNAME.github.io/emmy/`.
4. Open that address in Chrome. Check that the header says `emmy` and `v0.7 web`.

GitHub's official instructions: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

Never commit or upload the separate private school template pack, booklets, screenshots or lesson JSONs to the public repository. Only upload the contents of this ZIP. Check school policies for website access and storage of teaching materials. The website code is public; imported files are processed in your browser, not sent to an application server. Use trusted copies of the application and projects.

## Prepare and teach

- Open / New → New lesson, or Open JSON for an existing `.maths.json` project.
- Templates → choose the separate private `emmy-school-templates-private.json` → Apply template pack → confirm. This replaces the backgrounds included in that pack. For old lessons with other custom backgrounds, keep them or individually apply the appropriate school images instead. New lessons created in the same tab inherit the active templates.
- You can also upload individual blank 16:9 PNG/JPG/WebP backgrounds using Templates. Direct PDF/PPTX template conversion remains in the desktop version; export a blank slide as an image first.
- Save JSON downloads the editable lesson with all background images, screenshots, rendered equations, parameters, notes and timers embedded. Use school-approved Drive or other permitted storage to transfer that file. On another computer, just Open JSON. There is no automatic lesson saving; save again after changes or live generated questions. Reload/closing the tab discards unsaved work. The browser may prompt before discarding, but do not rely on it. Downloaded images are base64 encoded and increase JSON file size. Very large lessons may need splitting; imports are limited to 100 MB.
- Existing v0.6 and earlier projects can be opened. Legacy built-in backgrounds were not embedded, so apply the private pack after opening an old lesson if necessary; then Save JSON. Custom embedded backgrounds, screenshots and equations remain in the project. The web edition's JSON format remains version 1.
- Teach mode: timer with jingles, annotation, answer reveal, blank board, live Magic Duplicate and Rotate 3D are retained. Ink and live rotations remain session-only as in v0.6.
- Export → PowerPoint or PDF creates static raster slides locally; PPTX notes are editable. The project JSON remains the editable source.
- Appearance preferences may be stored in local browser settings; lesson content is held in the tab until downloaded, not in browser storage or on a server. No cross-device sync is provided. Keep a PowerPoint/PDF backup for teaching.

## Local preview (optional)

From this directory on your Mac run `python3 -m http.server 8080 --bind 127.0.0.1`, then visit http://127.0.0.1:8080. Stop with Ctrl+C. No pip install needed. Don't open index.html directly using file:// (browser file restrictions can interfere with asset loading). This edition doesn't include a Mac launcher.

## Technical notes

`app.js`, `toolkit.js` and `teaching.js` retain the visual editor, generators and classroom tools. `web-engine.js` replaces backend equation and export functionality with locally bundled MathJax and PptxGenJS, plus a JPEG-backed PDF writer. All site references are relative, for repository subpath hosting. PNG/JPEG/WebP lesson assets are embedded data URLs. Vendor licences are included in `vendor/`.

Tested in isolated Chromium with the actual JavaScript and bundled libraries: private template pack, equation rendering, image file import, JSON download and re-opening in a fresh page, PowerPoint and PDF creation and Teach mode. Output files were checked for valid slide/notes entries and PDF page structure. Normal navigation to a hosted URL was blocked in the test environment; static asset loading was simulated for isolated testing. GitHub deployment, clipboard permission behaviour, school network access, and classroom touchscreen/audio require real-world testing. This is a beta. No website has been published on your behalf.
