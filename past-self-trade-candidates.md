# past-self-trade — candidates log

Bounty: **One Line to Your Past Self Before That Trade**
Slug: `u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966`
Pot: $2, top 3 ($1 / $0.60 / $0.40) · FREE entry
Deadline: 2026-12-06T09:25:00Z (16:25 +07 06/12)
Round 1 cutoff: 2026-12-05T17:23:17Z (00:23 +07 06/12)
Gate: `/output/entry.txt` = UTF-8 text, 1–280 chars, exactly ONE line, no explanation.

Method: LIGHT 1-pass (full V2.1 daily quota already used). Playbook
`~/workspace/makefun/winners-playbook.md` read before writing.

Judge criteria, IN ORDER:
1. Addressed to past self before a specific trade.
2. Sharpest — would most plausibly have stopped the trade.
3. Funniest or most painfully true.
4. Specific about a real situation / number / moment.
5. One line, no explanation.

## 1. Five candidates (each a different device)

| # | Device (playbook) | Line | Chars |
|---|---|---|---|
| C1 | Specific number that would stop the trade | Don't put $3,000 into $PEPE at 0.000014 — by Friday it's 0.000006 and you're calling it a long-term hold. | 105 |
| C2 | Self-reference (the line is about writing the line) | You're one click away from the trade that turns you into the guy who writes warnings to his past self. | 102 |
| C3 | Reversal at the last word | This coin will 10x — your account, in the opposite direction. | 61 |
| C4 | Deadpan literal | Congratulations, you bought the top. The chart will now explain what the word 'top' means. | 90 |
| C5 | First-person confession | I know the group said 10x. I also know you saw the mint function in the contract. Don't click buy. | 98 |

Anti-pattern check: no coffee, no generic deadline, no robots, no "don't FOMO /
do your research". Every candidate names one specific trade moment.

## 2. Pairwise tournament (winner decided by criteria in order)

| Duel | Winner | Why (deciding criterion) |
|---|---|---|
| C1 vs C2 | **C1** | (4) exact prices + amount vs C2's generic "one click"; C2 names no trade |
| C1 vs C3 | **C1** | (4) C3 is punchy but names no coin, price, or moment |
| C1 vs C4 | **C1** | (4) "the top" is generic; C1 has asset + entry + exit prices |
| C1 vs C5 | **C1** | (3) "calling it a long-term hold" is the funnier, more painfully true sting; C5 is sharper on (2) but loses on (3) |
| C2 vs C3 | **C3** | (3) reversal lands harder than the meta joke |
| C2 vs C4 | **C4** | (3) deadpan "the chart will now explain" beats the generic meta line |
| C2 vs C5 | **C5** | (2)+(4) mint-function red flag could actually stop the trade |
| C3 vs C4 | **C3** | (3) "in the opposite direction" is the tighter twist |
| C3 vs C5 | **C5** | (2)+(4) specific contract detail beats a generic reversal |
| C4 vs C5 | **C5** | (2)+(4) same reason — C4's "top" could be any trade |

Win/loss table:

| Candidate | W | L |
|---|---|---|
| C1 | 4 | 0 |
| C5 | 3 | 1 |
| C3 | 2 | 2 |
| C4 | 1 | 3 |
| C2 | 0 | 4 |

Top 2 advance to polish: **C1, C5**.

## 3. Polish — 3 tightened variants each

### C1 variants
- V1a: Don't put $3,000 into $PEPE at 0.000014 — by Friday it's 0.000006 and you're calling it a long-term hold. (105)
- V1b: Don't buy $PEPE at 0.000014 with $3,000 — by Friday it's 0.000006 and you're calling it a long-term hold. (104)
- V1c: Past me, don't put $3,000 on $PEPE at 0.000014 — by Friday it's 0.000006 and you're calling it a long-term hold. (112)

### C5 variants
- V5a: I know the group said 10x. I also know you saw the mint function in the contract. Don't click buy. (98)
- V5b: The group said 10x, but you already read the contract — mint function live, no liquidity lock. Walk away. (105)
- V5c: You checked the contract yourself: mint function live, no liquidity lock. The group saying 10x doesn't change that. (115)

Re-duel among variants: **V1c wins**. "Past me," directly satisfies
criterion 1 (addressed to past self) which V1a/V1b only imply; V1c keeps
every number and the "long-term hold" sting at the end. V1b's word order
("buy ... with $3,000") is clunkier. V5b/V5c tighten C5 but still lose to
V1c on criterion 3 — the long-term-hold self-deception is funnier and
more universally recognised than a contract detail most entrants won't
feel in the gut.

## 4. Stress test vs 3 decent baselines (common motifs a typical entrant would write)

- B1: Don't FOMO into that coin — do your research first. (51)
- B2: Past me, don't buy the top. You'll regret it tomorrow. (53)
- B3: That trade will lose you half your money. Trust me, I'm you from the future. (78)

| Duel | Winner | Why |
|---|---|---|
| Final (V1c) vs B1 | **V1c** | B1 is generic advice with no trade, no number, no joke |
| Final (V1c) vs B2 | **V1c** | B2 addresses past self but names no asset, price, or amount |
| Final (V1c) vs B3 | **V1c** | B3 has the future-self frame but no specific situation; V1c's exact prices + long-term-hold punch win on (3) and (4) |

Final line beats all 3 baselines. No re-polish needed.

## 5. Final line

> Past me, don't put $3,000 on $PEPE at 0.000014 — by Friday it's 0.000006 and you're calling it a long-term hold.

- Characters: **112** (verified by `python3 -c "print(len(...))"` and by the local test run)
- Lines: exactly 1
- Encoding: UTF-8 (em dash U+2014)
- Gate check: 1 ≤ 112 ≤ 280 ✔, one line ✔, non-whitespace ✔
