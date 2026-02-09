## Deck assets (screenshots)

Put your screenshots in this folder with **exact filenames**:

- `SS1-A.png` — Stats Dashboard (top fold: title + KPI cards + Pending Actions)
- `SS2-B.png` — Signals Dashboard charts view (**optional**)

Then generate the `.pptx`:

```bash
cd /Users/heena/Desktop/Hackathon/darwin-multi-agent
python3 -m pip install --upgrade python-pptx
python3 scripts/generate_micro_deck_pptx.py --assets ./deck-assets --out ./Darwin_Hackathon_5min.pptx
```

Open the resulting `Darwin_Hackathon_5min.pptx` in PowerPoint or import into Google Slides.

