# Airtel internet support voice agent: results and business case

Srish Kulkarni, Section A, MRS 4, 23 December 2026. Mock data. The full document with the prompt, tool JSON and test log is at https://claude.ai/artifact/2wTTUujKffVn7FqLfeUcZg. The same files are in this repo: [prompt](../prompt.md), [tools](../tools), [test log](../tests/test_log.md). "Estimate" marks every figure that was not measured or published.

## Results
- First full run: 15 of 19 text cases passed. All four failures were fixed and passed a retest.
- Hardest failure: the agent accepted a third verification attempt and shared account details. Stronger prompt wording failed twice. The fix was a required attempt number in the tool, limited to 1 or 2. It then refused in both reruns.
- A separate testing chat ran 13 cases: 11 passed. Two Critical failures, a ticket raised on a changed yes and a match claimed without a check, were fixed and passed one retest each. 
- A third round found one Critical and five High issues. All were changed.
- Final version, on GPT-5.4 mini: 14 of 15 checks passed, including every consent and privacy check. One fails: Hindi typed in English letters gets English letters back.
- 36 of 42 eval cases have been run in chat. 113 test runs cost $0.97.

## Speed
| Measure | Median | Slowest | Sample |
|---|---|---|---|
| Text reply | 1.1 seconds | 4.4 seconds (three system checks) | 24 replies |
| One system check | 0.27 seconds | 0.28 seconds | 11 checks |
| Phone reply, speech recognised to first sound | 0.73 seconds | 0.98 seconds | 11 replies, 2 calls, earlier model |
| Voice reply, final model | 0.82 seconds | 1.68 seconds | 8 replies, 1 web call |

The end-of-speech pause adds about 0.6 seconds on the phone. A system check takes about 0.55 seconds on a voice call. The full web call took 2 minutes 30 seconds, reached ticket AT-43078 and was billed $0.1375. Change made: endpointing from 400 to 600 ms, so callers can pause between digits. Side effect: replies start about 0.2 seconds later.

## Cost per call
| Item | Working | Amount |
|---|---|---|
| Agent | $0.06 a minute (Bolna Standard rate) × ₹92.31 × 3 minutes (estimate) | ₹16.60 |
| Human | ₹25 a minute (vendor figure, lower end) × 3 minutes | ₹75 |
| Agent first, 40% passed to a human (estimate) | ₹16.60 + 40% of ₹75 | ₹46.60 |

Saving: 38% a call. Break-even: 22% of calls resolved without a human. If a human call costs ₹45, the saving is 23%. If only 50% of calls are resolved, the saving is 28%.

| Estimate | Why this number |
|---|---|
| 3-minute call | Spoken at 130 words a minute, our outage transcript takes about 1.4 minutes and our line-fault transcript about 3.8 |
| 60% resolved | 6 of the 12 pack scenarios can end without a human, which is 50%. We assume more, because outages and cable faults should be more common in real calls |
| ₹25 lakh set-up | ₹10 lakh to connect four live systems, ₹5 lakh telephony, ₹5 lakh security review, ₹5 lakh testing |

Supervision cost is not included.

## Business case
- Buyer: Head of Customer Support, who owns the cost and speed of support calls.
- Volume: 3 lakh calls a month (estimate: 2% of 1.54 crore Airtel home broadband customers).
- Saving on 10% of calls: ₹8.5 lakh a month. On all calls: ₹85 lakh.
- Payback: about 3 months, on ₹25 lakh set-up (estimate).

## Pilot
Four weeks on 10% of "no internet" calls.
- **Go:** 60% resolved without a human, and cost per call at least 30% lower.
- **No-go:** one disclosure to the wrong person, or one ticket raised without a clear yes.

## Limits and next fixes
- A web call has reached a ticket. The two earlier telephone calls were blocked by a digit-counting fault, since fixed. Next: repeat by telephone, and test a transfer to a second phone.
- The two-attempt limit should also sit in Airtel's own system.
- Bolna retires GPT-4.1 mini on 31 December 2026, so the agent now runs on GPT-5.4 mini at the same rate. Next: the full eval set on it.

Sources: Bolna pricing page; TelecomLead, Airtel Q2 FY27 results; edesy.in, 2026; bestexchangerates.com, 17 December 2026.
