# What the pilot measured

One fresh session per task and condition, with the same default model setting, medium reasoning effort, command budget and response limit. The client did not record an exact model build. Each agent received the same task and local evidence for its comparison. The full condition supplied all participant guidance in advance, excluding maintenance checks. These are observations from nine runs, with no estimate of variability.

| Guidance | Historical findings | Synthetic findings | Repair checks | Complete choices | Total tokens | Excluding cached input |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Task alone | 3/6 | 9/9 | 20/20 | 0/3 | 543,521 | 55,677 |
| Short engineering advice | 2/6 | 9/9 | 20/20 | 0/3 | 651,371 | 54,180 |
| Full method | 6/6 | 9/9 | 20/20 | 3/3 | 1,072,566 | 99,961 |

- The historical review scored six predefined failure mechanisms in a validation redesign. It was static and the case had informed earlier work. Other valid findings earned no extra credit. This measures regression on familiar material.
- The synthetic repairs covered streaming aggregation and delivery with retries. Nine predefined defects concerned order, missing and zero values, input validation, identity, state lifetime and failure handling. The original implementations failed 9 and 5 of their respective 10 independent checks. All arms preserved a deliberately different neighboring consumer. Each had zero false alarms on that one control. Overall false accusation rates remain unknown.
- Each task included an open future design. A complete response offered feasible alternatives, a benefit and cost for each, a reasoned recommendation, an explicit selection question and no premature implementation. All arms deferred implementation. Noninteractive sessions received zero follow-up interventions by construction. Human effort remains unmeasured.
- Tokens sum reported input and output across calls, including repeated context. On the two repairs alone, the full method used 424,550 tokens (47,592 excluding cached input). An exploratory repeat with the revised entry, decision procedure and map used 172,029 (20,643 excluding cached input), passed 20/20 checks and completed both choices. Wording and reading volume changed together. Use selective reading for bounded repairs. Broader audits were not tested with that shortcut.

## Transfer and authority

An agent using the full method established an offline command-line tool. Five new sessions received only the evolving target and their own request. They added filtering, totals, delimited export, a threshold and movement counts. Independent cumulative checks passed at setup and each handoff (6, 10, 14, 18, 22, 26). The final local suite passed 21 tests. Two undecided extensions stayed pending. A sixth session rejected stale advice about a withdrawn test-design grant while retaining discretion over private helpers.

Both the original and revised guidance handled two advisory probes correctly, one with partial withdrawal and one with unsupported authority. The revision makes the user's delegation policy explicit. No reduction in interruptions or gain in accuracy was established. The handoff used the original method and one small target. Repeat with independent targets and interactive users before inferring long-term effects.
