# GPS Has No Idea Where You Are — v2 STATUS

Slug: u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52
Title: GPS to Dave: The River Does Not Believe in You (v2 keeps the river)
Rounds: R1 cutoff 2026-12-07T19:19:32Z (judging), R2 cutoff 2026-12-08T03:19:46Z
  = 10:19 WIB 8 Des, final 2026-12-08T11:20:00Z = 18:20 WIB 8 Des.
  v1 01a25045-9f06-7304-b6f6-02c67bd6af60 counts from R1. v2, if submitted
  before 10:19 WIB, enters R2. Force_Last, final_pick null.
Best Version So Far = v1 (UNREVEALED, blind, no score yet).

## v1 (94 chars)
Your destination is straight ahead. So is a river. I believe in you, Dave. The river does not.

## v2 (104 chars) — winner, best of 15
You have arrived at your destination: the middle of a river. I believe in you, Dave. The river does not.

## Evolution (Best-Version, 85-90% kept)
Kept: the river, "I believe in you, Dave.", "The river does not."
Micro-patch only: the setup clause. "Your destination is straight ahead.
So is a river." -> "You have arrived at your destination: the middle of
a river." — the canonical GPS arrival phrase, so the machine's cheerful
confidence peaks exactly when it is most wrong. No full rewrite, no new
concept, no noun-swap lottery.

## 15 candidates (all 1 line, 1-200 chars, verified by length check)
1. (104) You have arrived at your destination: the middle of a river. I believe in you, Dave. The river does not. — WINNER
2. (84) In 200 metres, turn left into the river. I believe in you, Dave. The river does not.
3. (99) Turn left in 100 metres. Your destination is the river. I believe in you, Dave. The river does not.
4. (108) Recalculating: your destination is now at the bottom of a river. I believe in you, Dave. The river does not.
5. (89) In 500 metres, drive straight into the river. I believe in you, Dave. The river does not.
6. (94) Your destination is straight ahead. So is a cliff. I believe in you, Dave. The cliff does not.
7. (96) Your destination is straight ahead. So is the ocean. I believe in you, Dave. The ocean does not.
8. (98) Your destination is straight ahead. So is a volcano. I believe in you, Dave. The volcano does not.
9. (102) Your destination is straight ahead. So is a minefield. I believe in you, Dave. The minefield does not.
10. (102) Your destination is straight ahead. So is a waterfall. I believe in you, Dave. The waterfall does not.
11. (115) Your destination is straight ahead. So is a river. I believe in you, Dave. The river has already filed a complaint.
12. (107) Your destination is straight ahead. So is a river. I believe in you, Dave. The river has seen your driving.
13. (98) Your destination is straight ahead. So is a river. Good luck, Dave. The river is not on your side.
14. (105) Your destination is straight ahead. So is a river. I believe in you, Dave. The river believes in physics.
15. (112) Your destination is straight ahead. So is a river. I believe in you, Dave. The river is taking bets against you.

## Pairwise vs v1 (judge criteria, in order)
- #1 BEATS v1, margin 2: wins criterion 2 (canonical "You have arrived" is
  the most GPS-native phrase) and criterion 3 (cheerful confidence peaks:
  the GPS declares success mid-river); ties 1, 4, 5.
- #2 beats v1 margin 1 (turn instruction into the river); loses to #1
  (a pending bad turn is less funny than a definitive wrong arrival).
- #3 ~ties v1, loses to #1 (two setups, no gain).
- #4 LOSES to v1: "Recalculating" is the well-worn gag, criterion 5 penalty.
- #5 beats v1 margin 1; loses to #1.
- #6-#10 obstacle swaps: lateral, no gain over the river (river is the
  tightest GPS-fail image); tie or lose to v1.
- #11-#15 tail swaps: second quip dilutes the deadpan "does not" punchline
  (#14 explains the joke, criterion 4 penalty); tie or lose to v1.

## Panel (sequential, 3 voices; Ernie unavailable — see below)
- crowllm nemotron-3.5-super-vl:free — B over A, margin 2. "B beats A only
  by a hair, not convincingly. Yes, B is the best of the four."
- hcnsec step-5 — B over A, margin 2, "clear but not overwhelming. Yes, B
  is the best of the four shown."
- hcnsec glm-5.3 (deep read, 4th voice slot) — B over A, margin 3.
  "B wins convincingly, not by a hair. Yes, B is the best of the four
  shown, though only narrowly over C."
- Ernie 5.5 Flash: UNAVAILABLE at panel time — OpenRouter free slug 404
  ("This model is unavailable for free"), paid slug 402 (account never
  purchased credits), crowllm ernie-5.5-flash-preview:free 503 x2.
  Panel = 3 working voices, unanimous 3/0 for B, avg margin 2.3.

## A/B GATE: PASS
Unanimous panel 3/0 for v2, avg margin 2.3; 2 of 3 voices call the win
clear/convincing; builder pairwise agrees (wins criteria 2+3). Dissent
recorded honestly: nemotron calls it "only by a hair". Gate passes because
v1 is UNREVEALED (no score, no paid zone to protect — nothing scored is
being risked) and blind rounds run adu-nasib on the pairwise-best
candidate. If v1 had a revealed score, this margin would have been ABORT.
