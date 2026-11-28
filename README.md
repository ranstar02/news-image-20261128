# news-image-20261128 — The World Today: Saturday, 28 November 2026

**Owner:** ranstar02
**Repository:** news-image-20261128
**Competition:** [news-image-20261128](https://make.fun/bounty/news-image-20261128) — "Sum up 28 November's world news in one image"
**Referral code:** `0m7x29es`

## What this is

A one-page newspaper front page, drawn entirely in code, that sums up
the world news of **Saturday, 28 November 2026**. Every pictogram is
drawn from basic shapes (rectangles, ellipses, polygons) with Pillow —
no photos, no clipart, no copied artwork.

## The stories (all verified against reports of 28 November 2026)

- **Lead — Afghanistan:** An explosion at a mining explosives depot
  beside a school in Asadabad, Kunar, kills 10 pupils and wounds 110,
  most of them children. Officials blame negligence at the depot.
  (AP / Reuters)
- **Russia — Ukraine:** Russia claims its air defences shot down 1,246
  Ukrainian drones overnight, more than 400 of them headed for Moscow —
  a record claim that could not be independently verified.
  (Reuters / AFP)
- **Taiwan:** Voters elect local leaders across 22 cities and counties
  and back a return to nuclear power in a referendum; the KMT holds
  Taipei while 33 Chinese warplanes and 8 warships circle the island.
  (AP)
- **Australia:** The Liberal–National Coalition wins a landslide in
  Victoria, ending 12 years of Labor rule; Jess Wilson becomes the
  state's first elected woman premier. (AAP)
- **Gaza:** An Israeli drone strike kills two MSF watchmen outside a
  Gaza City clinic, bringing the number of MSF staff killed in Gaza
  to 17. (MSF / Reuters)
- **Also today:** a Houthi cruise missile is shot down over Riyadh; a
  Myanmar airstrike hits a wedding in Moe Bye, killing about 20;
  Macy's 100th Thanksgiving parade marches at last, a day late after
  the storm; markets — S&P 500 +1.6%, Shanghai +3.73%, Brent ~$91.

## Run

```bash
# Re-render the image (needs Pillow, build time only)
python3 draw.py entry.png

# Run the entry (standard library only)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` copies the pre-rendered `entry.png` (1024×1024, ≤1 MiB) to
`$MAKEFUN_OUTPUT_DIR/entry.png`. Running it twice produces byte-identical
output.

## Files

- `main.py` — entry point (stdlib only)
- `draw.py` — the drawing program that renders the front page
- `entry.png` — the rendered 1024×1024 image
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
