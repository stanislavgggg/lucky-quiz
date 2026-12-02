# Lucky Guru LT – quiz landing ("Rask savo bonusą per 15 sekundžių")

Dating-style chat funnel + Gen-Z pop maximalism. Single vanilla `index.html` (no build, no deps, no external scripts; one Google font: Unbounded), `server.js` (Node, no deps), `package.json`.

**Status: built and QA'd locally only. Not deployed, not pushed, nothing published.**

```
node server.js          # PORT=3000 by default, serves index.html on any path, GET /health -> ok
```

## Flow
1. **Hero** – chrome headline "Rask savo bonusą per 15 sekundžių", ribbon "Tik mūsų bendruomenei", mascot **Lucky** (inline SVG), CTA "Pradėti pokalbį".
2. **Chat** with Lucky – bubbles, typing dots, tappable chips, progress bar.
   - Step 1 **Tinder-style swipe cards** (slots / live casino / free spins / cashback): swipe right = like, left = nope. Touch + mouse drag, ✖️ / 💚 buttons and ←/→ keys as fallback. Liked cards + the later "priority" chip pick the offer dimension used by the matcher (see **Matching** below). The first liked card is the "primary" preference (headline wording and `quiz_pref`). Nothing liked -> falls back to slots.
   - Step 2 amount chips (10 / 20 / 50 €+). Step 3 priority chips (biggest bonus / spins without hassle / safety net / fast withdrawals).
3. **Matching** animation -> **"Tai match!" + NN% atitikimas** (89–98%, relative fit among the five brands for these answers — a fun number, not a statistic).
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
| `questions` | Swipe cards (`pref`), amount chips, priority chips (icon, title, desc). Keys `v` drive the matcher (`slots`, `live`, `freespins`, `cashback` / `bigbonus`, `spins`, `safety`, `fast` / amounts `10`,`20`,`50`). |
| `brands` | Per brand: display fields (`name, initial, color, tag, headline, byPref, minDeposit, wager, expiry, safetyNet, code, codeAuto, ctaExtra, todo, ctaUrl, src`) plus **`enabled`**, **`deadline`**, and **`attrs`** (see Matching). |
| `brandOrder` | Tie-breaker only when two brands have the same score. First in this list wins the tie. |
| `matchPct` | `{min:89, max:98}`. Shown % is scaled from the brand's score vs the min/max scores of all enabled brands for these answers. **Fun fit number, not a real statistic** (the footer says so). |
| `passParams`, `passKeys`, `prefParam` | URL param passthrough to `ctaUrl` (see below). |
| `enabled` (per brand) | `false` drops that brand from matching and results in one line. Taboobet stays `true`; commercial may switch it off for December. |
| `deadline` (per brand) | `registration24h` (Pike only): stylish 24h countdown from first visit (`lgq_v2_first`, never resets). Copy states the real rule: the welcome bonus is valid **24h after registration**. Expired: a graceful note, no timer reset. `null` = no timer. |
| `showTodoMarks` | `true` = remaining unknown fields render a red **TODO** chip. |
| `matchMs`, `matchAutoMs`, `typingMs` | Animation timings. |
| `track(event, data)` | Pushes to `window.dataLayer` and `console.log("[track]")`. No external scripts. |

### Tracking events
`page_view`, `quiz_start`, `swipe` (card, liked), `answer` (pref/amount/prio), `match_view` (brand, pct), `result_view` (brand, runner_up, pct, locked), `reveal`, `alt_view`, `code_copy`, `cta_click` (brand, pref, amount, prio, url, seconds_left), `quiz_restart`.

### URL params
## Matching (how a brand is chosen)

The winner is **not** picked from a hand-tuned answer-to-points matrix. Each brand has numeric **offer attributes** in `CONFIG.brands[id].attrs`. `score()` ranks **enabled** brands from the user's answers and those attributes. **"Kitas variantas"** is the next-best brand by the same score (then by `brandOrder`). Set `enabled: false` on a brand (e.g. Taboobet if commercial drops it for December) to remove it in one line.

### Offer attributes (`attrs`)

| Field | Meaning | Values (Kasparis, Dec 2026) |
|---|---|---|
| `bonusAmountMax` | Welcome bonus cap in EUR | Pike **3682**, Spinhub **1500**, Hercules **1000**, Sweetsino **300** (featured wager-free pack; alt welcome up to 500 is not scored), Taboobet **0** (400% of 1st deposit — euro cap unknown) |
| `freeSpins` | Total free-spin count in the pack | Pike **400**, Taboobet **400**, Hercules **150**, Spinhub **100**, Sweetsino **100** |
| `freeSpinsFirstDeposit` | How many of those FS come on the 1st deposit (tie-break for "most FS") | Taboobet **400**, Spinhub / Sweetsino **100**, Pike **100**, Hercules **50** |
| `cashbackPercent` | Cashback % | Pike **20** (10% daily + 10% weekly), Taboobet **20** (up to 20% on lost deposits), others **0** |
| `cashbackNoWager` | Cashback is withdrawable without wagering | Pike **true**, others **false** / unknown |
| `liveCasino` | Offer is confirmed usable / strong on live tables | all **false** (not confirmed — no live boost) |
| `minDeposit` | Numeric minimum in EUR. **0 = unknown and passes the deposit filter** (do not invent a number) | Pike **10**, Hercules **20**, Taboobet / Spinhub / Sweetsino **0** (unknown) |
| `noWager` | Welcome bonus / FS have no wagering (strong safety signal) | Hercules **true**, Sweetsino **true** (SWEET pack), others **false** |
| `fastPayout` | Fast-withdrawal claim | all **false** (unknown) |

Promo codes (display only, not scored): Sweetsino `SWEET` (user must enter it before the 1st deposit). Taboobet `GMBIGBONUS` is auto-applied by the tracker — the card shows "Kodas pritaikomas automatiškai", no copy button. Spinhub has no code (old `GIFTS` offer withdrawn).

### Scoring rules

1. Brands with `enabled: false` are ignored.
2. **Deposit filter (hard).** If the user picked a start amount (10 / 20 / 50 EUR) and **at least one** enabled brand has a *known* `minDeposit` that is `<=` that amount, or an unknown min (`0`), only brands that fit can win. Hercules (`20`) drops out of a **10 €** start. Unknown mins always fit. If somehow nobody fits, the filter is skipped.
3. **Liked cards + priority chip pick the dimension** (signals stack):
   - Free spins liked **or** priority "spins" -> most `freeSpins`, plus a smaller weight on `freeSpinsFirstDeposit` (so 400 FS all on the 1st deposit beats 400 FS spread over 4 deposits).
   - Priority "big bonus" **or** slots liked -> highest known `bonusAmountMax`.
   - Cashback liked **or** priority "safety" -> highest `cashbackPercent`, plus a strong boost if `cashbackNoWager` (Pike) or `noWager` (Hercules, Sweetsino).
   - Live casino liked -> large boost only if `liveCasino: true`. **No brand is confirmed live**, so this dimension currently does nothing; other answers still decide.
   - Priority "fast" -> `noWager` (plus a small weight for package size, so Hercules beats Sweetsino when the min deposit fits), then `fastPayout`.
4. **Ties** go to the earlier entry in `brandOrder` (`taboobet`, `pike`, `spinhub`, `sweetsino`, `hercules`).
5. The match % is rescaled to 89-98 from the scores of enabled brands for this answer set.

Worked examples with the current attributes:

- Liked **free spins**, start **20 €**, prio **spins** -> **Taboobet** (400 FS, all on the 1st deposit) over Pike (400 FS over 4 deposits). Runner-up: Pike.
- Same likes but start **10 €** -> same (both fit; Hercules min 20 is filtered out).
- Liked **cashback**, prio **safety** -> **Pike** (20% cashback withdrawable without wagering) over Taboobet (20% cashback, wagering unknown).
- Liked **live**, prio **big bonus** -> **Pike** (highest known bonus cap, 3682 €). No confirmed live offer.
- Liked **slots**, start **20 €**, prio **big bonus** -> **Pike** (3682 €). Runner-up: Spinhub (1500 €).
- Prio **fast**, start **20 €** -> **Hercules** (no wagering, min 20). At **10 €**, Hercules is filtered out and **Sweetsino** (also no wagering) wins that signal.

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

Offer texts (Dec 2026, from Kasparis) replace the earlier wheel-brief placeholders. Spinhub is now a 300% / 1 500 € + 100 FS starter pack (the old 4000 € + 150 FS / `GIFTS` offer was removed). Hercules tracker is the same path as r199, served over **https** (plain http returned 500).

## PLACEHOLDERS – still unknown
Red TODO chips only where a real number or term is still missing (`showTodoMarks: true`):
- **Min deposit** not given for **Taboobet, Spinhub, Sweetsino** (copy says "patikrink pas operatorių"; `attrs.minDeposit` is 0 so they still pass the deposit filter — do not invent a number).
- **Wagering** of the welcome bonus not given for **Taboobet, Spinhub**, and Pike's *welcome package* (Pike cashback itself is withdrawable without wagering).
- **Taboobet** welcome euro cap (we have 400% + 400 FS, not a max €).
- **Live-casino eligibility** for every brand (no `liveCasino` boost until confirmed).
- **Advertised expiry** besides Pike's 24h-after-registration welcome window (other brands: neutral "galiojimą patikrink pas operatorių").
- **Legal footer**: real URLs for "Atsakingas lošimas", "Privatumo politika", "Taisyklės"; official helpline in `legal3`.
- **Taboobet December**: commercial may drop the brand — flip `enabled: false`.
- Compliance: check LT rules for bonus advertising wording and the affiliate disclosure before launch.

## QA (done locally)
Served with `node server.js`, driven with headless Chrome (Playwright) at 390×844, 375×667, 430×932 and 1440×900, Pike and Taboobet paths, returning-visitor reload, expired countdown, `prefers-reduced-motion`, param passthrough. No console errors / page errors; no horizontal overflow. Screenshots in `shots/`. `qa.py` re-runs the whole check (needs `playwright` + Chrome; server on :4173).

`src/` + `build.sh` are just the dev pieces `index.html` was assembled from; `index.html` is the deliverable and can be edited directly.

### Cutout styling notes (transparent mascots)
The three mascots are used as **transparent cutouts** (`.cut` class: white sticker outline + hard ink shadow + pink glow, `floaty` idle animation): hero (pops over the burst), chat avatars (head/horns pop out of the glowing circle), "Tai match!" (pops out of the left circle), result card (peeks over the top edge of the card with a caption sticker). Sizing knobs in CSS: `--hero-w` (hero width, default 88%), `.mpeek .wrap` width, `.av.photo>img` width/clip-path, `.duo .a.me .cut`. Check them once on the real art – the page was built/QA'd with stand-in cutouts.
