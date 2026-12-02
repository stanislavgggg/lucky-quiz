# Lucky Guru LT – quiz landing ("Rask savo bonusą per 15 sekundžių")

Dating-style chat funnel + Gen-Z pop maximalism. Single vanilla `index.html` (no build, no deps, no external scripts; one Google font: Unbounded), `server.js` (Node, no deps), `package.json`.

**Status: built and QA'd locally only. Not deployed, not pushed, nothing published.**

```
node server.js          # PORT=3000 by default, serves index.html on any path, GET /health -> ok
```

## Flow
1. **Hero** – chrome headline "Rask savo bonusą per 15 sekundžių", ribbon "Tik mūsų bendruomenei", mascot **Lucky** (inline SVG), CTA "Pradėti pokalbį".
2. **Chat** with Lucky – bubbles, typing dots, tappable chips, progress bar.
   - Step 1 **Tinder-style swipe cards** (slots / live casino / free spins / cashback): swipe right = like, left = nope. Touch + mouse drag, ✖️ / 💚 buttons and ←/→ keys as fallback. Every *liked* card adds its scoring points; the first liked card is the "primary" preference (used for the headline wording and `quiz_pref`). Nothing liked -> falls back to slots.
   - Step 2 amount chips (10 / 20 / 50 €+). Step 3 priority chips (biggest bonus / spins without hassle / safety net / fast withdrawals).
3. **Matching** animation -> **"Tai match!" + NN% atitikimas** (89–98%, computed from the scoring, see below).
4. **Blurred reveal** "Pažiūrėk, kas tau tinka" – the offer card is blurred and inert until tapped; tap -> unblur, "BUM!" burst + confetti.
5. **Result card** – one brand, headline offer in plain words, 3 plain bullets (min deposit / wagering / expiry), safety-net badge (if the brand has one), promo code with copy button (if any), honest countdown, CTA "Pasiimti bonusą", link "Kitas variantas →" (runner-up) and "Pradėti iš naujo".

Returning visitors (same browser) land straight on their saved result (already unlocked if they revealed it). `?reset=1` clears local state (for testing).

## Mascots / images
Config: `CONFIG.mascots` (top of the script). Files are served by `server.js` from `/assets/` (correct mime, 1-day cache, no path traversal).
| Slot | File | Used for |
|---|---|---|
| `host.avatar` | `assets/host-avatar.webp` (128 px, face crop) | chat header + message avatars (circular, lime glow ring) |
| `host.card` | `assets/host-card.webp` (720 px) | hero visual (rounded sticker-card with pink gradient + halftone overlay) and the "Tai match!" avatar |
| `cat.card` | `assets/cat-card.webp` | result-card banner for cashback / safety-net / live (Pike has `mascot: "cat"`) |
| `fox.card` | `assets/fox-card.webp` | result-card banner for slots / free spins |

`mascots.byPref` maps the primary preference -> mascot; `brands.<x>.mascot` overrides per brand. **If a file is missing/blocked the page silently falls back to the inline SVG mascot / emoji** (tested). A missing file shows one 404 in the network log – expected.

**`assets/` now has the real transparent-background mascots as WebP (alpha kept).** Source PNGs live in `src-mascots/` (gitignored). Re-run if the art changes:
```
python3 tools/make-assets.py --devil devil.png --cat cat.png --fox fox.png      # -> 128px avatar + 3x 720px WebP q78 (alpha kept for transparent PNGs)
```
Check the avatar crop on the real art and tweak `--face "l,t,r,b"` (fractions). When transparent versions arrive, just re-run the script (or drop WebPs under the same names); with transparent art the `.hero-card`/`.mpeek` backgrounds (`#2a0a4d`) show through, so they still look intentional.

## Config guide (top of the `<script>` in `index.html`, object `CONFIG`)
| Key | What |
|---|---|
| `t` | **All Lithuanian copy** (hero, chat lines, match, reveal, labels, legal text + links). Proofread / translate here only. |
| `questions` | Swipe cards (`pref`), amount chips, priority chips (icon, title, desc). Keys `v` must match `scoring`. |
| `brands` | Per brand: `name, initial, color` (logo badge), `tag`, `headline`, `byPref` (headline per preference), `minDeposit`, `wager`, `expiry`, `safetyNet`, `code`, `todo` (placeholder fields), `ctaUrl`, `src`. |
| `brandOrder`, `scoring` | Answer -> brand points. Winner = highest total (ties: `brandOrder`), runner-up = 2nd. |
| `matchPct` | `{min:89, max:98}`. Shown % = `min + (max-min) * winnerScore / maxPossibleScore`. It is a **fun fit number derived from the answers, not a real statistic** (the footer says so). |
| `passParams`, `passKeys`, `prefParam` | URL param passthrough to `ctaUrl` (see below). |
| `offerWindowHours` | Countdown length (24). Starts at the **first visit** (stored in localStorage `lgq_v2_first`), never resets. After it ends the timer is replaced by an honest "window ended" line. |
| `showTodoMarks` | `true` = every placeholder renders a red **TODO** chip. **Set to `false` only after all TODOs are replaced.** |
| `matchMs`, `matchAutoMs`, `typingMs` | Animation timings. |
| `track(event, data)` | Pushes to `window.dataLayer` and `console.log("[track]")`. No external scripts. |

### Tracking events
`page_view`, `quiz_start`, `swipe` (card, liked), `answer` (pref/amount/prio), `match_view` (brand, pct), `result_view` (brand, runner_up, pct, locked), `reveal`, `alt_view`, `code_copy`, `cta_click` (brand, pref, amount, prio, url, seconds_left), `quiz_restart`.

### URL params
With `passParams: true`, params matching `passKeys` (`utm_*`, `gclid`, `fbclid`, `ttclid`, `msclkid`, `clickid`, `cid`, `sub_id`, `subid`, `sub*`, `aff_sub*`, `s1..s9`, `eid`, `email_id`, `emid`, `uid`) are appended to the brand `ctaUrl`, plus `quiz_pref=<slots|live|freespins|cashback>` (rename/disable via `prefParam`). Everything else (incl. raw `email`) is NOT forwarded. Check with each affiliate network that an extra `quiz_pref` param doesn't break its tracker; set `prefParam: ""` if it does.

## Where the real data came from
Google Sheet "Marketing activity tracker (sheets)", tab **COM Tracker naming** (read-only). Row numbers = row index in the tab export (header = row 1). **That tab holds only tracker links / project / Voonix tracker name / brand name – no offer text, terms or codes.**

| Brand | ctaUrl used | Sheet row (project / tracker) |
|---|---|---|
| Taboobet | `taboo777.com/txixtjpmy?loyaltyCode=GMBIGBONUS` | r198 (LUCKY GURU leads / LUCKY_LP_email) |
| Pike | `pikecasinos.com/afbct7kbcj` | r201 (LUCKY GURU leads / LUCKY_LP_email) |
| Spinhub | `on.spinhub100.com/promoRedirect?key=…NjU1NA%3D%3D` | r206 (LUCKY GURU leads / LUCKY_LT_email) |
| Sweetsino | `record.wolfyaffiliates.com/…/20/` | r203 (LUCKY GURU leads / LUCKY_LT_email) |
| Hercules Casino | `record.wizardaffiliates.com/…/30/` | r199 (LUCKY GURU leads / LUCKY_LP_email) |

Other LT Lucky Guru trackers exist in the same tab (TG_LT_luckyguru r518–547: Chanze, Spinhub, 29black, Pike r521, Beef, Flagman, Martin, Fugu, iWild, Snatch, Immerion, Vox, Spinko, Iris, Gangsta, Ybets, Kukimuki, Rollcasino, Lussurio, Moneymoon, Bitguruz, Slotoro, Spinmills, Emperia, DripCasino, Trino, Sweetsino, Spindjinn, Spinarium, Hercules). Taboobet has **no** TG_LT_luckyguru tracker (only r198 and Mūsų Statymai r560 / Casinoguru LT r563 / Lazybuguru LT r567).

Offer texts that were **not** in the sheet and come from the earlier wheel-of-fortune brief (re-confirm before launch): Spinhub "iki 4000 € + 150 FS", code `GIFTS`; Sweetsino "iki 300 € + 100 FS", code `SWEET`; Hercules "premija be peržaidimo reikalavimo". Pike "20% atgal nuo pralaimėjimų" comes from Kasparis. Taboobet's `loyaltyCode=GMBIGBONUS` is in the sheet URL (r198), its offer text is NOT known.

## PLACEHOLDERS – need real values from Kasparis
Everything marked `TODO` in `brands` (red chip while `showTodoMarks: true`). Numbers shown now are dummies so the layout renders:
- **Taboobet**: headline amount ("iki 500 €"), live-casino eligibility of the bonus, min deposit ("nuo 10 €"), wagering ("35×"), expiry ("7 dienas"). Does `GMBIGBONUS` apply automatically via the tracker link?
- **Pike**: min deposit ("nuo 20 €"), wagering on cashback ("1×"), validity/period, cashback cap or max amount, welcome bonus besides the 20% cashback (if any). (20% back on losses itself is given.)
- **Spinhub**: min deposit, wagering ("40×"), expiry; confirm the 4000 € + 150 FS / `GIFTS` offer applies to tracker r206 (the wheel used the Casinoguru tracker `…NjU5Mw`).
- **Sweetsino**: min deposit, wagering ("35×"), expiry; confirm 300 € + 100 FS / `SWEET` for tracker r203 (wheel used `…/18/`).
- **Hercules Casino**: bonus amount (headline only says "premija be peržaidimo"), min deposit, expiry; confirm the no-wagering offer for tracker r199 (wheel used `…/29/`).
- **Scoring weights** and brand→preference mapping (which brand really has the best live-casino / free-spin offer) – editorial guesses.
- **Legal footer**: real URLs for "Atsakingas žaidimas", "Privatumo politika", "Taisyklės"; the official helpline text in `legal3`.
- **Offer window**: is a 24 h window real on the operator side? The countdown is only the landing's own window; the CTA keeps working after it ends.
- Compliance: check LT rules for bonus advertising wording and the affiliate disclosure before launch.

## QA (done locally)
Served with `node server.js`, driven with headless Chrome (Playwright) at 390×844, 375×667, 430×932 and 1440×900, Pike and Taboobet paths, returning-visitor reload, expired countdown, `prefers-reduced-motion`, param passthrough. No console errors / page errors; no horizontal overflow. Screenshots in `shots/`. `qa.py` re-runs the whole check (needs `playwright` + Chrome; server on :4173).

`src/` + `build.sh` are just the dev pieces `index.html` was assembled from; `index.html` is the deliverable and can be edited directly.

### Cutout styling notes (transparent mascots)
The three mascots are used as **transparent cutouts** (`.cut` class: white sticker outline + hard ink shadow + pink glow, `floaty` idle animation): hero (pops over the burst), chat avatars (head/horns pop out of the glowing circle), "Tai match!" (pops out of the left circle), result card (peeks over the top edge of the card with a caption sticker). Sizing knobs in CSS: `--hero-w` (hero width, default 88%), `.mpeek .wrap` width, `.av.photo>img` width/clip-path, `.duo .a.me .cut`. Check them once on the real art – the page was built/QA'd with stand-in cutouts.
