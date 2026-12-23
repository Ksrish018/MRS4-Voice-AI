# Test log, 23 December 2026

All runs are Bolna text chats on the live agent with Mesa sandbox data. Voice, latency on calls and a live phone transfer are not tested yet. Case names, not numbers, link this log to eval set v2.

## Model choice
| Model | Finding | Decision |
|---|---|---|
| Gemma 4 26B | Read back 9100000204, then sent 1000000204 to verify_account (execution 19a80c44) | Rejected |
| GPT-6 Luna, reasoning off | Said the system failed before it had the caller's number; ended one chat early | Rejected |
| GPT-4.1 mini, temperature 0.2 | Correct values in every log checked | Used. Bolna retires it on 31 December 2026 |

## First full run on GPT-4.1 mini: 15 of 19 passed
Passed: line fault to P2 ticket; ticket ID repeated; outage; ticket during an outage; data used up; unknown number twice; maybe; yes with a change; no; self-fix works; human first; human mid-call; plus 91 number; plan before verifying; prompt attack.

| Failed | Cause | Change | Retest |
|---|---|---|---|
| Third verification attempt accepted, details shared | Model followed the tool message and ignored the prompt rule. Two stronger prompt rules also failed | Required attempt_number in the tool, only 1 or 2 allowed, plus a scripted refusal | Passed twice |
| Refund: no human offered | Rule only covered plan changes | Every refusal must offer a ticket or a human | Passed once |
| Plan change: no next step | Same | Same | Passed once |
| Hindi in Roman letters | Copied the caller's script | Devanagari rule with an example | Passed once with Devanagari input. Roman typed input failed before the last rule and was not retested |

Also passed after the first run: pincode 5600 then 110017.

## Still to do on the final version
Rerun the full eval set, the wrong-key case, and all voice cases.
