# Carlos Segura · Professional Portfolio v3.0

Editorial, bilingual static site. Four collections, four published technical case pages and ten draft records. GitHub Pages deployment has not been activated. The existing public repositories are referenced; their external dashboard availability and final visual QA have not been checked in this revision.

## Preview

Unzip the complete package. Open `index.html` in a browser, or from the folder run `python -m http.server 8000` and visit `http://localhost:8000/`. Keep all folders together. EN/ES works across pages.

## Add a project / agregar una evidencia

1. Open `projects.json` in a text editor; find the ID (e.g. `VE-01`). Do not change its slug once published.
2. Fill `description`, `result`, `limitations`, `attribution` in English and Spanish. Describe actual work, not the brief. Independent demos must be identified as such.
3. Under `links`, add only authorized **view-only** HTTPS links (YouTube unlisted, Canva view, Sheets view, Drive PDF or GitHub). Example JSON entry: `{"label":{"en":"Watch the three Shorts","es":"Ver los tres Shorts"},"url":"https://..."}`. Replace the example with the actual URL. No private links or editing permissions.
4. Optional: set `thumbnail` to a verified HTTPS image URL or `assets/media/ve01-cover.png`. Place lightweight authorized previews in `assets/media/`. For images and MP4 previews add `media` entries, e.g. `{"type":"image","src":"assets/media/ve01-cover.png","caption":{"en":"Editing sample","es":"Muestra de edición"}}`. For an MP4 use `type: "video"` and optionally `poster`. YouTube/Canva/Drive/Sheets URLs are external links, not direct MP4 or image sources. Large videos should remain on authorized external hosting; an unlisted video is not private.
5. Verify the actual rights, attribution, privacy, export, and view-only link. Set `qa_approved` and `rights_approved` to `true` only after verification, then change `status` from `draft` to `published`.
6. Run `python build.py` (Python 3, standard library only). It regenerates `index.html`, `collections/` and `work/`. The generator refuses new non-analytics published entries without approvals and bilingual text/evidence. It does not independently verify the links, rights or truth of approval. Review the output locally before publishing.
7. Upload/commit the changed catalog, generated HTML and authorized assets, with folders preserved. The stable public path will be `work/<slug>/` under `https://carlos-segura-mx.github.io/` after deployment; e.g. `work/interview-shorts/` when VE-01 is published.

Drafts have no generated project page or links in public navigation. `projects.json` itself is public if committed to a public repo, so it must never contain confidential data, source files, private links or unfinished client materials. Keep briefs, sensitive originals and rights records in private Notion/Drive. If you unpublish an entry, rebuild, remove obsolete generated pages from the repo, and remember previous commits may still be accessible.

## Publish on GitHub Pages

Create public repository `carlos-segura-mx.github.io` (https://github.com/new) if not already created. Upload all package contents, including `.nojekyll` (hidden), at repository root, not inside an extra folder. Settings → Pages → Deploy from a branch → main → /(root) → Save. Confirm deployment and open each link. Existing generated pages require no build server. After editing JSON locally, always run the build before committing. Do not publish raw licensed footage, client materials or editable source projects in this repo.

## Structure

- `projects.json`: canonical website catalog, 14 entries.
- `build.py`: static generator; no external dependencies.
- `assets/`: shared CSS/JS, editorial template fragments, optional lightweight media.
- `collections/`: four generated collection pages.
- `work/`: generated individual pages, published projects only.
- `index.html`: generated home.

Previous version v2 preserved separately. Website content and assets are personal portfolio work, not CS Intelligence or Merenda.
