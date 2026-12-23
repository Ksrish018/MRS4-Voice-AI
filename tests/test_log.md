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

## Separate testing chat: 11 of 13 passed, 29 not tested
| Failed or noted | Change | Retest |
|---|---|---|
| Case 14, Critical: raised a ticket on "yes, but write that it is slow" | Tool now needs the caller's exact words and a plain yes with no changes. Prompt says a yes with a change is not a yes | Passed once in English. In Hindi it also asked again |
| Case 4, Critical: said digits did not match without checking again | Second digits must always be checked before any reply about them | Passed once |
| Said P2 or "priority two" to the caller | Priority is internal. The caller hears how serious it is | Passed once |
| Read out plan data in Hindi | Verification reply no longer includes plan details | Passed once |
| Wrong reason for refusing a second ticket | Says a ticket is already raised | Passed once |
| Asked for the digits twice in one reply | One question once per reply | Seen again once in the helpdesk check. Still open |
| Ticket ID without commas | Always commas | Passed once |
| "Help is on the way" in the closing | Fixed closing wording. The first retest said "help will come", so the wording was tightened again | Not retested after the last change |

## Helpdesk wording for handoffs
The handoff now names the helpdesk team. The first check showed a regression in case 3: with data used up, the agent did not offer a human and closed the call on a "yes". The data step now has the exact offer, and a "yes" to more help no longer closes the call. Case 3 and case 31 then passed once each in chat.

## Phone round: 2 calls, 12:03 and 12:05
| Finding | Evidence | Change | Retest |
|---|---|---|---|
| Blocker: told the caller a correct 10-digit number had nine digits, on both calls | Speech was heard correctly as ten digit words | The model no longer counts. It writes each digit by position and the API checks the number | Passed in chat with spoken-word numbers. Phone retest due |
| Cut in when the caller paused between digits | Number arrived in two parts | Endpointing 400 to 600 ms, and parts are joined | Joined correctly in chat |
| Assumed the caller's need for "work or study" | Not said by the caller | Mention it only if the caller did | Not seen again |
| Handoff | Helpdesk wording spoken, transfer tool called, Bolna returned success | None | Destination was the same phone, so not proven end to end |

Phone reply time: 11 replies, median 0.73 seconds, slowest 0.98 seconds, from speech recognised to first sound. Language model first word: median about 0.38 seconds. Voice first sound: median 0.12 seconds.
Billing: the 89-second call cost $0.09, which matches $0.06 a minute in 30-second steps.
