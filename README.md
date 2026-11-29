# One-Bell AMRAP Builder

Personal kettlebell workout builder (single-file web app). Hosted with GitHub Pages and installed on iPhone via Safari → Share → Add to Home Screen.

- Workout log is stored only on the device (browser storage). Use **Log → Export log** for backups and **Import log** to restore.
- Works offline after the first visit (`sw.js`). After uploading a new `index.html`, bump `VERSION` in `sw.js`.

## Source
`src/` holds what `index.html` is built from: `build_data.py` (+ `docs.py`, `patches.py`) produces `kettlebell_data.json`; `build_app.py` merges it with `app_template.html` and `tokens.css` into `index.html`.

```
cd src && python3 build_data.py && python3 build_app.py && cp index.html ../index.html
```
