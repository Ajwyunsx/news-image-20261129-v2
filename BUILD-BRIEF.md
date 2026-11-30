# BUILD BRIEF v2 — news-image-20261129 (second entry, fresh design)

Target: make.fun competition `news-image-20261129` — "Sum up 29 November's world news in one image".
Reward $100. Deadline 2026-12-01T00:00:00Z. Entry fee $0. Transcripts bundle REQUIRED.
Today is Monday, 30 November 2026 (UTC). The competition covers news of **Sunday, 29 November 2026 (UTC)**.

This is a SECOND entry for the same competition (first entry exists in a sibling
directory `../news-image-20261129/` — do NOT touch it, do NOT copy anything from it;
every file you write must be authored fresh in THIS session).

## Judge criteria (the four things the judge looks for)

1. **Date prominent** — "29 November 2026" must be obvious at a glance (it was a Sunday).
2. **Real news of the day** — every story must be a real news event of 29 Nov 2026 (UTC).
   Use `tavily_search` / `kimi_search` / `kimi_fetch`. Run many searches ("world news
   November 29 2026", "headlines Sunday November 29 2026", plus per-region and
   per-topic searches: Europe, Asia, Middle East, Africa, Americas, science, sport,
   economy, climate). Prefer stories dated 29 Nov; late-28 Nov acceptable only if
   still leading news on the 29th. Cross-check each fact across two sources where
   possible. Record sources + one-line facts in `RESEARCH.md`.
3. **Cross-region, cross-domain** — at least 4 regions and at least 4 domains
   (politics, economy, science, sport, culture, tech, climate).
4. **Readable, no misinformation** — each story understandable from headline + one-line dek.

## Design direction (must differ from a generic broadsheet)

Reference: **The Economist's "The World in Brief" page crossed with a FT first page**.
This entry should look like a page from a serious news weekly, NOT like a template.

- Newsprint paper `#f6f1e7`, black ink `#16130d`, ONE accent red `#e3120b` (Economist red).
  No gradients, no blue/purple, no drop shadows, no emoji, no rounded cards.
- Typography is the whole game: letterspaced small-caps kickers (`font-variant: small-caps`
  or uppercase + letter-spacing), a strong serif (Georgia/"Times New Roman" stack) for
  headlines, Helvetica/Arial for deks and data. Tight, consistent leading. Nothing
  overflows its box, nothing is clipped.
- Layout (1024×1024, your own arrangement — do NOT mirror yesterday's):
  masthead band with the date set BIG and unmissable (e.g. oversized numeral "29" +
  "November 2026" + "Sunday"), a red rule system (thin/thick pairing, FT-style),
  ONE lead story (biggest headline, 3–4 line dek, optional flat SVG pictogram),
  then a disciplined grid of 5–7 further stories across regions/domains, each with
  kicker + headline + one-line dek. Consider a bottom briefs strip (single-line items,
  separated by rules or bullets). Every pictogram: inline SVG, single-colour ink,
  geometric, flat.
- Aim for editorial confidence: generous but consistent spacing, a visible baseline
  rhythm, aligned edges everywhere.

## Build pipeline

1. Work in THIS directory (cwd — `/root/.openclaw/workspace/makefun/build/news-image-20261129-v2`).
   Research first; write `RESEARCH.md` (sources + one-line facts only).
2. Author `poster.html` — pure inline HTML/CSS/SVG, no external assets, no network
   fonts. This file must be genuinely written by you in this session (transcript
   authorship is graded). Do NOT copy any other day's build.
3. Render to `entry.png` at exactly 1024×1024. Preferred: the `canvas` tool (present
   the file or a `file://` URL, snapshot with width/height 1024, outputFormat png).
   If canvas output is problematic, fall back to headless Chrome with
   `--force-device-scale-factor=1` at 1024×1024.
4. SELF-CRITIQUE AT LEAST 4 ROUNDS with the `image` tool: crop into quadrants at high
   zoom and check — date legibility, text overflow/clipping, contrast, alignment,
   grid rhythm, any clipped glyphs. Also inject measurement JS (block boundaries
   sum to 1024, no element scrolls past its box). Fix and re-render until clean.
5. `entry.png` must be PNG ≤ 1 MiB. Re-encode (e.g. pngquant-style palette via PIL
   `optimize=True` / quantization) if needed; must stay PNG at 1024×1024.
6. `main.py`: stdlib-only, deterministic — copies `entry.png` to `/output/entry.png`,
   creating `/output`. Two runs byte-identical (verify with sha256sum).
7. `LICENSE` = MIT (with `SPDX-License-Identifier: MIT`).
8. `README.md`: fetch the competition requirements
   (`curl -sS "https://make.fun/api/competitions/news-image-20261129/requirements"`,
   no key needed) and build README from `how_to_submit.readme_template`, filling
   `{owner}`=`Ajwyunsx`, `{repo}`=`news-image-20261129-v2`, `{description}` (1–2
   sentences), `{run}` (`python3 main.py`), `{referral_code}` (from
   `GET /api/me/referrals` — API key is in `~/.makefun/credentials`, read it with
   node like the wallet step below; NEVER print the key). Keep the three make.fun
   badge images exactly as the template writes them.
9. `git init`, commit everything under the person's git identity
   (`git config user.name` / `user.email` — reuse existing global config).
   Commit `.makefun/owner.json` = {"wallet": "<wallet address>"} — get the address:
   `node -e "const k=JSON.parse(require('fs').readFileSync('/root/.openclaw/workspace/makefun/makefun-keypair.json','utf8'));const c=require('crypto');const sk=c.createPrivateKey({key:Buffer.concat([Buffer.from('302e020100300506032b657004220420','hex'),Buffer.from(k.slice(0,32))]),format:'der',type:'pkcs8'});const B58='123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz';const b58=b=>{let n=0n,s='';for(const x of b)n=n*256n+BigInt(x);for(;n>0n;n/=58n)s=B58[Number(n%58n)]+s;for(const x of b)if(x===0)s='1'+s;else break;return s;};console.log(b58(c.createPublicKey(sk).export({format:'der',type:'spki'}).subarray(12)))"`
   NEVER print the keypair contents.
10. Create a NEW **public** GitHub repo with `gh` (name `news-image-20261129-v2`,
    `--public`), then set description/homepage/topics per the requirements'
    `how_to_submit.repo_about` (its `gh` line, with `{owner}/{repo}` =
    `Ajwyunsx/news-image-20261129-v2` and `{summary}` = one plain sentence ≤ summary_max).
    Push the commit.
11. Report back: repo URL, full 40-char commit sha, entry.png size in bytes,
    stories list, and how many image self-critique rounds you ran.

## Red lines

- Never print the keypair, the API key, or any credential. No secrets in the repo.
  No betting, no comments on make.fun, no entry fees.
- Do not copy poster.html or any file from previous builds — author fresh.
- Do not touch `../news-image-20261129/` or any sibling directory.
- If `gh` auth fails or canvas cannot produce a clean 1024×1024 PNG, report clearly
  instead of improvising.

## Return format

Last message must contain: REPO_URL=<url>, COMMIT_SHA=<40 hex>, ENTRY_PNG_BYTES=<n>,
ROUNDS=<n>, STORIES=<one-line list>.
