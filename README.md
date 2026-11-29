# emmy · v0.8 web

A browser-only edition of emmy v0.6 for static hosting, including GitHub Pages. No Python, Node build step, account, API, database or third-party CDN. The school-specific template images are **not** included in this publishable directory. The default backgrounds are generic and original.

## Publish with GitHub Pages

1. Unzip `emmy-web-v08.zip`. Create a new public repository called `emmy` on https://github.com/new (or a different name if you prefer).
2. Upload **the contents** of the `emmy-web` folder to the repository root, including the `templates` and `vendor` directories and `.nojekyll`. `index.html` should be in the root, not inside an extra folder. On macOS, Cmd+Shift+. toggles hidden files in Finder. Alternatively, add an empty `.nojekyll` file using GitHub's Create new file option.
3. Commit the files to `main`. Open Settings → Pages. Under Build and deployment, choose Deploy from a branch, select `main` and `/(root)`, and Save. GitHub will display the published address once deployment succeeds, typically `https://YOUR-USERNAME.github.io/emmy/`.
4. Open that address in Chrome. Check that the header says `emmy` and `v0.8 web`.

GitHub's official instructions: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

Never commit or upload the separate private school template pack, booklets, screenshots or lesson JSONs to the public repository. Only upload the contents of this ZIP. Check school policies for website access and storage of teaching materials. The website code is public; imported files are processed in your browser, not sent to an application server. Use trusted copies of the application and projects.

## Upgrade an existing GitHub Pages site

Replace the contents of the existing repository with the contents of this folder. The changed files are `index.html`, `app.js`, `style.css`, `web-engine.js`, `diagnostics.js` (new), and `README.md`. Commit all six together, wait for the Pages deployment to finish, and refresh the site (Cmd+Shift+R on Mac, Ctrl+Shift+R on Windows). Check the header reads v0.8 web. Existing JSON lessons remain compatible. Keep your old version and any lesson files as backups.

## New in v0.8

- **Link**: add a display label and an HTTP(S) URL, or select an existing text block and enter a website link in Properties. In Teach mode, turn Pen, Eraser and Rotate 3D off and click the link. It opens a new tab without passing a referrer. Browser or school restrictions may prevent opening some websites; leave fullscreen if necessary. Links are saved in JSON and included as hyperlink regions in PowerPoint and PDF. Teacher notes remain plain text. Links are not fetched or previewed by emmy.
- **Diagnostic question**: thirteen original topic recipes, eight variants each, four answer choices and a reason for every choice. Edit the question, choices, reasons and correct letter, or choose Write my own. Rotate answer positions. The default is a 20-second timer. Reveal answers shows the correct answer; Explain choices opens the debrief. Go back to the question without losing ink. Use Edit diagnostic on the slide to change answers and explanations together; it rebuilds the layout and notes. If you manually edit the individual slide blocks or the diagram, verify and update the diagnostic's answers and explanations before teaching. Custom questions are text-only in the builder, but images may be added using the usual slide editor. Do not treat any distractor as definitive evidence of a misconception; ask for reasoning. The recipes are not copied from Diagnostic Questions or formally validated. Spot the mistake and the older three-option quick checks remain available.

## Privacy and school use

The app has no account, analytics, database or lesson upload endpoint. Questions, images, notes, diagnostics, imported templates, ink and live rotation are kept in tab memory. JSON, PDF and PowerPoint are generated locally and downloaded. Only appearance and audio preferences are written to localStorage (key `maths-studio-preferences`); the site does not retain lesson files there. Files you put on Google Drive or another storage service follow that service's and your school's policies. GitHub Pages receives ordinary asset requests and logs visitor IP addresses for security (https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages). External links open external sites, which have their own privacy practices. The site's Content Security Policy restricts scripts and fetches to the site's own origin, blocks external frames and external images, and permits embedded image data. This is defence in depth, not a security audit. The school browser, network and operating system may retain history, downloads or logs. Avoid pupil-identifiable information, only use approved storage and resources, and keep private lesson JSON/template packs out of the repository. Anyone who can access a lesson JSON can read its content, including hidden answers and notes; it is not encrypted. Do not distribute teacher copies to pupils.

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

## v0.8 test notes

JavaScript syntax checks and isolated Chromium tests passed for the new diagnostics editor, answer reveal and debrief, link-opening handler (intercepted), MathJax rendering, JSON download, and PDF/PPTX export. Exported PDF link annotations and PowerPoint hyperlink relationships were inspected. All 104 variants had four distinct answer strings and one marked correct choice. The simulated test used local assets and did not test the new CSP under real HTTP hosting; school network, browser navigation, popup restrictions, touch input and actual deployed-site behaviour remain unverified.
