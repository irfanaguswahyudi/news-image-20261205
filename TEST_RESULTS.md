# TEST_RESULTS.md — news-image-20261205

## 1. Determinism (render.py run 2x)

```
$ python3 render.py && python3 render.py
rendered entry.png
rendered entry.png
$ sha256sum entry.png   (after each run)
47beb1ee09c02304ab60ea56fbc153550509d46864a86643a91d0fa258f516a7
47beb1ee09c02304ab60ea56fbc153550509d46864a86643a91d0fa258f516a7
```
PASS — byte-identical across two renders.

## 2. Sandbox simulation (grader conditions)

Ran `main.py` from cwd `/` as user `nobody` with `python3 -P -s`
against a read-only copy of the package (simulating /bot):

```
$ sudo -u nobody env MAKEFUN_OUTPUT_DIR=/tmp/bot_sim/out python3 -P -s /tmp/bot_sim/repo/main.py
exit=0
-rw-r--r-- 1 nobody nogroup 231271 /tmp/bot_sim/out/entry.png
sha256 cedae3e9e9868ad336dd02b9c5868c791b923661772bf23f0a56300cf2bb293d (identical)
mode 0644
```
PASS — exit 0, byte-identical output, mode 0644. (First attempt failed only
because sudo strips env vars and the sim out-dir was root-owned — both sim
artefacts, fixed by passing the env explicitly and chmod 777 on the sim dir.)

Re-run on the FINAL file (sha 47beb1ee…):

```
$ sudo -u nobody env MAKEFUN_OUTPUT_DIR=/tmp/bot_sim2/out python3 -P -s /tmp/bot_sim2/repo/main.py
sandbox exit=0
47beb1ee09c02304ab60ea56fbc153550509d46864a86643a91d0fa258f516a7  /tmp/bot_sim2/out/entry.png
47beb1ee09c02304ab60ea56fbc153550509d46864a86643a91d0fa258f516a7  entry.png
mode 0644
```
PASS — exit 0, byte-identical, mode 0644.

## 3. main.py copy test

```
$ MAKEFUN_OUTPUT_DIR=/tmp/out_test python3 main.py
exit=0; /tmp/out_test/entry.png 231,407 B, sha256 47beb1ee… (identical)
```
PASS.

## 4. Image properties

```
$ python3 -c "from PIL import Image; im=Image.open('entry.png'); print(im.size, im.format)"
(1024, 1024) PNG
$ ls -l entry.png
-rw-r--r-- 231407 entry.png   (≤ 1 MiB: PASS)
```

## 5. No-network check

```
$ grep -nE "requests|urllib|socket|http" render.py main.py
no network imports found
```
PASS.

## 6. Text-fit measurement (PIL getlength, before final render)

- Stat labels (9pt bold, max 160px): 116.0 / 110.3 / 111.0 / 85.5 / 64.7 / 73.0 — all fit.
- Big headlines (21pt serif bold, max 310px): all 1 line. Big decks ≤223.2px
  (max 310). WHY lines: 2 each (max 2).
- Small decks (10pt, max 179px): 3 truncations caught and fixed before the
  final render — panel 8 (187.2px), panel 9 (197.3px), panel 13 (188.5px);
  all re-measured to fit after shortening.
- Index lines (9pt, max 490px): none over.
- Regions line 485.0px (max 996); footer 549.4px (max 996); date-check 2 lines.

## 7. Kit check

RUN 06 Dec 11:0x WIB (kit segar news-image-20261205, diunduh ulang 04:01 UTC
karena situs menaikkan level kit; tarball baru sha256 1c7cf387…):
`node cli/makefun.mjs check --kit . --repo . --worktree
--transcripts ~/workspace/makefun-bounty/bundles/news-image-20261205-transcripts.tar.gz`
**14 passed, 0 failed, 5 skipped, 5 checked at submission.**
thinking_reproduces **80,6%** (1.405/1.742 authored; entrypoint main.py 28
authored lines). Bundle sha256
9f48bc99edc1956ad401d4b553012b7d36684024c1447ffe31daac461108b687
(722.489 B, 4 sesi + 4 usage rows). Sisa 5 cek at-submission (repo_public,
repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot)
dicek situs saat submit — butuh repo GitHub publik baru + push.

## 8. Midday refresh (12:40 UTC, sha ede6e2ff…)

Stories refreshed 08:00 → 12:40 UTC (research 12:42–12:55 UTC, 2+ sources
per CONFIRMED item): panel 1 Kyiv toll 5 hurt → 4 killed + 17 hurt;
panel 2 Reko Diq ~30 held → 950 freed, ~24 held; panel 3 Fujian deck adds
10 in hospital; panel 4 F-16 deck adds Iran friendly-fire claim (attributed);
panel 5 BTC $50K → $42K, -67% from $126K; panel 6 Tunisia boat → tanker
hit off Fujairah (new scene_tanker); index 25/36/41 (Hasan SCOTUS / Gambia
votes / Tunisia boat); timeline 01:44 / 02:49 / 04:56 / 10:47 UTC; pin 36
Banjul added, pin 6 Mahdia dropped; regions W ASIA 6 / N AMER 14 /
AFRICA 3 / S AMER 2 (still sums to 42).

### 8a. Determinism (render.py run 2x)

```
$ python3 render.py && python3 render.py
ede6e2fff7ecf6721ff6114fce1619f7f4803f25ca37ca9e07169bd82f6c74b1  entry.png
ede6e2fff7ecf6721ff6114fce1619f7f4803f25ca37ca9e07169bd82f6c74b1  entry.png
```
PASS — byte-identical across two renders. (1024x1024 PNG, 231,821 B.)

### 8b. Sandbox simulation (grader conditions)

```
$ sudo -u nobody env MAKEFUN_OUTPUT_DIR=/tmp/bot_sim3/out python3 -P -s /tmp/bot_sim3/repo/main.py
sandbox exit=0
ede6e2fff7ecf6721ff6114fce1619f7f4803f25ca37ca9e07169bd82f6c74b1  /tmp/bot_sim3/out/entry.png
ede6e2fff7ecf6721ff6114fce1619f7f4803f25ca37ca9e07169bd82f6c74b1  entry.png
mode 0644
```
PASS — exit 0, byte-identical, mode 0644. (First two attempts failed on sim
artefacts only: repo files 640 so nobody could not read them, and entry.png
not yet copied into the sim repo — both fixed, no code change.)

### 8c. Text-fit measurement (PIL getlength, before render)

- Stat labels (9pt bold, max 160px): 105.8 / 104.2 / 111.0 / 113.0 / 64.7 / 73.0 — all fit.
- Big headlines (21pt serif bold, max 310px): all 1 line (max 265.7). Big decks ≤246.2px.
- WHY lines: 2 each (max 2); panel 2 WHY wraps 309.8/310 — fits, tightest line in file.
- Small headlines (12pt bold, max 179px): all wrap to ≤2 lines, max 177.4.
- Small decks (10pt, max 179px): all 1 line, max 172.3.
- Index lines (9pt, max 490px): none over (max 299.5).
- Regions line 485.0px (max 996); location lines 429.6 / 430.6px (max 996).

### 8d. Vision-check

Full page + map zoom + small-panel zoom + big-panel zoom + 512px resize,
all read by eye — see CHECKLIST.md §4 entry #5. PASS, no defects.

## 9. Evening refresh (17:40 UTC, sha 01728deb…)

Stories refreshed 12:40 → 17:40 UTC (research 17:48–17:56 UTC, 2+ sources
per CONFIRMED item): panel 1 Kyiv toll 4 → 12 across Ukraine (Reuters
nationwide toll via Moneycontrol 20:32 IST + The Hindu 21:53 IST);
panel 2 Reko Diq ~24 held → ALL FREED, 1,000+ evacuated, 8 killed,
7 militants dead (ISPR statement via Aaj/24NewsHD/Thursday Times/NewsPulse/
HUM; tag CONFIRMED → OFFICIAL, figures not independently verified);
panel 4 F-16 deck adds Iran's drone-boat seizure claim (AA + Moneycontrol +
Defence Blog + Gulf News); panel 6 headline → "2 TANKERS HIT OFF UAE COAST"
(UKMTO via Haaretz + JBizNews: 2nd tanker 15 nm east of Dibba, delayed
report, condition unknown); index 25/30/36 (Hasan new stay bid denied /
Houthi Riyadh threat replaces Cuba leaflets / Gambia polls close);
timeline 01:44 / 04:56 / 15:02 / 17:00 UTC; regions W ASIA 7 / N AMER 13
(still sums to 42). Fujian toll CONFIRMED unchanged at 26 (Xinhua 7pm Sat).
Congo–Rwanda "treaty signed" item REJECTED: it is the 1-year anniversary of
the Dec 4, 2025 signing, reported Dec 4 — not a Dec 5 event. No small panel
displaced: no afternoon lead was harder than panels 6/7/14 and verified
to 2 sources.

### 9a. Determinism (render.py run 2x)

```
$ python3 render.py && python3 render.py
01728debfe1138282e3185a3b0b5e2cc836b9474796dad0969295ae05f955e29  entry.png
01728debfe1138282e3185a3b0b5e2cc836b9474796dad0969295ae05f955e29  entry.png
```
PASS — byte-identical across two renders. (1024x1024 PNG, 230,536 B.)

### 9b. Sandbox simulation (grader conditions)

```
$ sudo -u nobody env MAKEFUN_OUTPUT_DIR=/tmp/bot_sim5/out python3 -P -s /tmp/bot_sim5/repo/main.py
sandbox exit=0
01728debfe1138282e3185a3b0b5e2cc836b9474796dad0969295ae05f955e29  /tmp/bot_sim5/out/entry.png
01728debfe1138282e3185a3b0b5e2cc836b9474796dad0969295ae05f955e29  entry.png
mode 0644
```
PASS — exit 0, byte-identical, mode 0644. (First attempt failed on a sim
artefact only: sim dirs created 770 by umask so nobody could not read them;
second attempt failed because the out dir was not yet writable; both fixed
with explicit chmod, no code change. Main.py copy test also PASS: exit 0,
identical sha.)

### 9c. Text-fit measurement (PIL getlength, before render)

- Stat labels (9pt bold, max 160px): 116.7 / 115.2 / 111.0 / 113.0 / 64.7 / 73.0 — all fit.
- Stat numbers (30pt bold, col 166px): max 92.6 ("1,000+") — all fit.
- Big headlines (21pt serif bold, max 310px): all 1 line (max 265.7). Big decks ≤246.2px.
- WHY lines: 2 each (max 2), unchanged text.
- Small headlines (12pt bold, max 179px/line): "2 TANKERS HIT OFF UAE COAST" 191.1px wraps to 2 lines, allowed.
- Small decks (10pt, max 179px): "Iran claims friendly fire; boat seized." 159.5px fits 1 line; the longer "…drone boat seized." variant measured 187.9px and was REJECTED before render.
- Index lines (9pt, max 490px): none over (max 297.3).
- Regions line 485.0px (max 996); timeline lines ≤177.8px (col max ~430).

### 9d. Vision-check

Full page + big-panel zoom + small-panel zoom + map zoom + index zoom +
512px resize, all read by eye — see CHECKLIST.md §4 entry #6. PASS, no defects.

## 10. Late refresh (22:40 UTC, sha 66c8d42b…)

Stories refreshed 17:40 → 22:40 UTC (research 22:42–22:50 UTC, 2+ sources
per CONFIRMED item): panel 14 ICE shooting → HASAN EXECUTED BY FIRING
SQUAD (US Army statement via CNN + USA Today + Reuters + AP: pronounced
dead 1:17 p.m. CST = 19:17 UTC; 14-soldier squad; SCOTUS denied 2nd stay
bid <1 hr before; first US military execution since 1961, first firing
squad since WWII; new scene_squad drawn — flag at half-staff + empty chair
+ riflemen); ICE shooting moves to index 25; pin 14 relabelled FORT HOOD
(31.13, -97.78); timeline 17:00 Gambia → 19:17 Hasan executed (US Army);
index 32 wildlife crossing → IRGC claim "5 tankers hit by blasts in
Hormuz" (AP + Arab News + Le Temps + ANews carry the IRGC statement; AP
could not independently verify — carried as attributed claim, named source
IRGC); regions W ASIA 8 / N AMER 12 (still sums to 42). CHECKED BUT
UNCHANGED: Kyiv toll 12 (Reuters 15:02 UTC latest; "at least 9" is an
earlier partial); Fujian toll 26 (Xinhua 7pm Sat; Al Jazeera + CNA + Arab
News agree); Reko Diq figures (ISPR via Al Jazeera + Thursday Times, still
not independently verified; third figure set "31 killed / 354 rescued"
via SNN Finland only — NOT adopted); Gambia NO winner by 22:40 UTC
(2.93% reporting at 20:16 GMT; Darboe leads Janjanbureh partials only);
Ebola stays Africa CDC 12,515 / 6,166 (WHO 12,550 is a different count/date);
Houthi Farasan-port attack, MI6 AI warning, Polish Il-20 intercept (Dec 4)
all NOT swapped in — softer or not Dec 5. Masthead now LATE EDITION ·
COVERAGE THROUGH ~22:40 UTC. Stat strip unchanged.

### 10a. Determinism (render.py run 2x)

```
$ python3 render.py && python3 render.py
66c8d42bf7031d8a38442a65d1ac1fbd00c5553ccfbb3447d28261900ce3308f  entry.png
66c8d42bf7031d8a38442a65d1ac1fbd00c5553ccfbb3447d28261900ce3308f  entry.png
```
PASS — byte-identical across two renders. (1024x1024 PNG, 231,515 B.)

### 10b. Sandbox simulation (grader conditions)

```
$ sudo -u nobody env MAKEFUN_OUTPUT_DIR=/tmp/bot_sim6/out python3 -P -s /tmp/bot_sim6/repo/main.py
sandbox exit=0
66c8d42bf7031d8a38442a65d1ac1fbd00c5553ccfbb3447d28261900ce3308f  /tmp/bot_sim6/out/entry.png
66c8d42bf7031d8a38442a65d1ac1fbd00c5553ccfbb3447d28261900ce3308f  entry.png
mode 0644
```
PASS — exit 0, byte-identical, mode 0644. (First attempt failed on a sim
artefact only: the sim out dir was root-owned 755 so nobody could not
write it; fixed with chmod 777, no code change.)

### 10c. Text-fit measurement (PIL getlength, before render)

- Stat labels (9pt bold, max 160px): unchanged 116.7 / 115.2 / 111.0 / 113.0 / 64.7 / 73.0 — all fit.
- Big headlines (21pt serif bold, max 310px): unchanged, all 1 line (max 265.7). Big decks ≤246.2px.
- WHY lines: 2 each (max 2), unchanged text.
- Small headlines (12pt bold, max 179px/line): "HASAN EXECUTED BY FIRING SQUAD" 221.8px wraps greedy to "HASAN EXECUTED BY FIRING" 175.1px / "SQUAD" 87.3px — 2 lines, both fit.
- Small decks (10pt, max 179px): "First US military execution since 1961." 170.1px fits 1 line.
- Index lines (9pt, max 490px): none over (max 278.8, index 25).
- Regions line 485.0px (max 996); location line 2 422.1px (max 996); timeline text 179.5px + 62px time offset (col max ~430).

### 10d. Vision-check

Full page + big-panel zoom + small-panel zoom + panel-14 zoom + map zoom +
index zoom + 512px resize, all read by eye — see CHECKLIST.md §4 entry #7.
PASS, no defects.
