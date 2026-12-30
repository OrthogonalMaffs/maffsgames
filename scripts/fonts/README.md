# Pinned web fonts, for the phone-fit checks only

Contract FONT-FIT (Jon, 10 Oct 2026). **No page loads these files.** Every page still asks the CDNs for KaTeX and
its text faces, exactly as before. The phone-fit checks intercept those requests and serve these copies instead
(`bank_common.real_font_response`), so a check measures a page in the fonts a student's phone draws, not the
runner's fallback font, with no network and the same bytes every run.

Regenerate everything here with `python scripts/fonts/fetch-fonts.py`, then re-check `SHA256SUMS` in the diff.

| Folder | What | Source | Licence |
|---|---|---|---|
| `katex/` | KaTeX **0.16.9** (the version every page loads from `cdn.jsdelivr.net`): `dist/katex.min.css`, `katex.min.js`, `contrib/auto-render.min.js`, every `fonts/*.woff2` | the npm registry's tarball, `registry.npmjs.org/katex/-/katex-0.16.9.tgz` | code: MIT (`katex/LICENSE`); fonts: SIL OFL 1.1, as their own name table says (MathJax-derived; `licences/katex-fonts-OFL.txt`) |
| `google/css/` | every Google Fonts stylesheet the site requests (each distinct `css2?…` URL in the repo's `.html`, `.js` and `.css`), as headless Chromium receives it | `fonts.googleapis.com`, fetched with Chromium's user agent | — |
| `google/gstatic/` | every font file those stylesheets name, by its `fonts.gstatic.com` path | `fonts.gstatic.com` | per family, below |
| `google/manifest.json` | each css2 query string → its stylesheet file | | |
| `licences/` | each family's licence text, from Google's fonts repository | `github.com/google/fonts` | |
| `dejavu/` | **Not a web font.** Ubuntu 24.04's `fonts-dejavu-core` and `fonts-dejavu-mono` 2.37-8, the bare runner's fallback faces, checksum-pinned. CI's container jobs unpack them from here to pin `sans-serif` and `monospace` (the workflow's "Pin fallback fonts" step); until 27 Oct 2026 every job fetched them from Launchpad, and when that slowed (5-7 s a job to 15-84 s from 26 Oct) every job's setup did (contract SHARD) | `launchpad.net` (the Ubuntu archive as fallback) | Bitstream Vera licence; DejaVu changes public domain (`licences/dejavu-copyright.txt`) |

Google families, as each font file's name table (ID 14) states, with the text in `licences/`:

- **SIL OFL 1.1:** Outfit, JetBrains Mono, Nunito, Press Start 2P, Share Tech Mono, Bebas Neue, Playfair Display,
  Courier Prime, Patrick Hand.
- **Apache 2.0:** Special Elite.

Both licences allow these files to be copied and redistributed, with their licence text, which is in `licences/`.

## Kept current (TEST-ASSETS-LOCAL, Jon, 21 Dec 2026)

Every browser check answers a request for KaTeX or the Google fonts from these copies, never from the internet
(`check-site.py`'s tier 1, tier 3 and `open_guarded_page` count any that reach the network anyway and fail on one), so the
copies must not drift from what the CDNs serve. Three checks keep them current, each with a plant:

1. `test-real-fonts.py` fails a page, script or stylesheet that names a KaTeX CDN version other than the pinned one (so
   there is one version): a KaTeX upgrade updates the copy in the same PR (`KATEX_TGZ` here, `KATEX_CDN` in
   `bank_common.py`, then run `fetch-fonts.py`).
2. `test-real-fonts.py` fails a page that asks Google for a stylesheet (a family or a weight) with no copy here.
3. The workflow's `assets` job runs `fetch-fonts.py --compare`: every file a CDN serves from `SHA256SUMS`, fetched live
   and hashed. On the nightly full run a changed or vanished file FAILS naming the file and this refresh command:

   ```
   python scripts/fonts/fetch-fonts.py
   ```

   then commit `scripts/fonts/`. An upstream that cannot be reached is a WARN. On a pull request or a push the same
   comparison runs with `--warn-only`. `fetch-fonts.py --selftest` holds the plants (no network).

**A page that asks for a stylesheet not pinned here** (a new `css2?` query) gets it blocked, as every check did
before, and draws in the fallback font. Re-run `fetch-fonts.py` when a page changes its Google Fonts link.
