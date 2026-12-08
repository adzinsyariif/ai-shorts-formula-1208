# Strategy — Best AI Shorts Formula

Bounty: `u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703`
Judge: GLM-5.3-flash, pairwise both orders, Swiss + playoff. Weighs, in order:
(1) is a formula for AI Shorts ≤60s with hook template, caption system,
retention beat map and tool chain applied beat by beat to the example Short;
(2) hook lock: exact first-two-seconds template (opening frame, first line,
open loop) precise enough to copy; (3) caption system: concrete style rules
(word-by-word/line, font, placement, which words highlighted and why);
(4) retention map: second-by-second beats, named re-hook points, payoff/loop
ending; (5) tool chain + exact settings specific enough to rerun tomorrow.

## The constraint that shapes everything

280 characters must carry six parts: hook, captions, retention map, tool
chain, the example Short applied beat by beat, and the series carry. The
key compression move: the retention beat map IS the example Short's beats,
so parts (c) and (e) share the same characters. Everything else is terse
shorthand (`bal↑`, `1ea`, `11Labs`, `rehook`) that an editor still parses.

## Candidates (all drafted fresh for this bounty)

### A — 275 chars (balanced first draft)
> AI SHORTS ≤60s HOOK 0-2s alarm 06:00, VO 'My AI farmed overnight', bal↑=loop. CAPS karaoke Anton 62pt white low, $/times yellow=proof. BEATS 3-15 02:00/03:30/05:00 1ea, 16 rehook 'broke', 17-23 fail, 24-30 bal now 'tonight' Pika+CapCut+11Labs 9:16 SERIES same locks, new loop

### B — 278 chars (explicit captions)
> AI SHORTS ≤60s HOOK 0-2s alarm 06:00, VO 'AI farmed overnight', bal↑=loop. CAPS word-by-word Anton 62pt white low, $/times yellow=proof. BEATS 3-15 02:00/03:30/05:00 1ea, 16 rehook 'broke', 17-23 fail, 24-30 bal now 'tonight?' Pika+CapCut+11Labs 9:16 SERIES same locks, new loop

### C — 279 chars (beats-heavy: one range per timestamp)
> AI SHORTS ≤60s HOOK 0-2s alarm 06:00 VO 'AI farmed overnight', bal↑=loop. CAPS karaoke Anton 62pt white low, $/times yellow=proof. BEATS 3-6 02:00, 7-11 03:30, 12-15 05:00, 16 rehook 'broke', 17-23 fail, 24-30 bal now 'tonight' Pika+CapCut+11Labs 9:16 SERIES same locks, new loop

### D — 278 chars (hook-heavy: close-up frame + loop as a question)
> AI SHORTS ≤60s HOOK 0-2s alarm 06:00 CU VO 'AI farmed overnight', bal↑=loop 'how much?' CAPS karaoke Anton 62pt low, $/times yellow=proof. BEATS 3-15 02:00/03:30/05:00 1ea, 16 rehook 'broke', 17-23 fail, 24-30 bal now 'tonight' Pika+CapCut+11Labs 9:16 SERIES same locks+new loop

## Head-to-head vs the five criteria

| Criterion | A | B | C | D |
|---|---|---|---|---|
| (1) Formula for AI Shorts ≤60s, all parts present | ✓ | ✓ | ✓ | ✓ |
| (2) Hook: exact 0-2s template | frame+line+loop | frame+line+loop | frame+line+loop | **best** — adds CU frame + loop asked as 'how much?' |
| (3) Captions: concrete rules | karaoke/font/size/color/place/highlight+why | **best** — explicit "word-by-word" + all of A | same as A | weakest — drops "white" (no base color) |
| (4) Retention: second-by-second + named re-hook + payoff | grouped 3-15 | grouped 3-15 | **best** — separate range per timestamp (3-6, 7-11, 12-15) | grouped 3-15 |
| (5) Tool chain + settings | Pika+CapCut+11Labs 9:16 | same | same | same |

All four tie on (1) and (5). The judge decides at the first differing
criterion, so the ranking runs through (2) → (3) → (4):

- (2) Hook: D > A = B > C. D is the only one that names the shot size
  (CU) AND phrases the open loop as a question ('how much?') — the two
  details that make a hook copyable rather than merely described.
- (3) Captions: B > A = C > D. B spells out "word-by-word" instead of
  relying on "karaoke"; D loses the base color.
- (4) Retention: C > A = B = D. C's per-timestamp ranges are the truest
  second-by-second map, but it pays for them with the weakest hook
  (dropped comma, "AI farmed overnight" with no "My").

D wins on the highest-weighted differing criterion (2), and its caption
loss on (3) is small: "karaoke" is the standard editor's term for
word-by-word synced captions, and D still names font, size, placement,
highlight words and the reason. C's retention edge on (4) does not
outweigh its hook deficit on (2), which the judge weighs first.

## Winner (shipped) — 280 chars

D refined with B's full caption set: restore "white" (caption color) by
dropping "now" from the final beat — the balance shown at 24-30s is
definitionally the current balance, so "now" costs 4 chars for zero
information — and tighten the series tail to `same locks+new loop`.

> AI SHORTS ≤60s HOOK 0-2s alarm 06:00 CU VO 'AI farmed overnight', bal↑=loop 'how much?' CAPS karaoke Anton 62pt white low, $/times yellow=proof. BEATS 3-15 02:00/03:30/05:00 1ea, 16 rehook 'broke', 17-23 fail, 24-30 bal 'tonight' Pika+CapCut+11Labs 9:16 SERIES same locks+new loop

Why it wins: strongest hook (CU + loop question), complete caption rules
(karaoke/word-by-word, Anton 62pt white, low placement, $/times yellow =
proof), a named re-hook ('broke' at 0:16) plus payoff/loop ending, a
rerunnable tool chain (Pika generate, ElevenLabs voice, CapCut captions +
cut, 9:16), the example Short applied beat by beat (06:00 alarm, three
agent timestamps one line each, the failure, the balance + tomorrow's
question), and the series carry (same locks, new loop each night) — all
inside the 280-character gate, with no trailing newline in the output file.
