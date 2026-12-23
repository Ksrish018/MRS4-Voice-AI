# Test log, 23 December 2026

Bolna text chats on the live agent with Mesa sandbox data, plus one round of two phone calls. Case numbers and names link this log to eval set v2.

## Model choice
| Model | Finding | Decision |
|---|---|---|
| Gemma 4 26B | Read back 9100000204, then sent 1000000204 to verify_account (execution 19a80c44) | Rejected |
| GPT-6 Luna, reasoning off | Said the system failed before it had the caller's number; ended one chat early | Rejected |
| GPT-4.1 mini, temperature 0.2 | Correct values in every log checked | Used for rounds 1 to 3 and the phone calls. Replaced because Bolna retires it on 31 December 2026 |
| GPT-5.4 mini, low reasoning | Correct values in the logs checked. Same rate | Final model |

## First full run on GPT-4.1 mini: 15 of 19 passed
Passed: line fault to P2 ticket; ticket ID repeated; outage; ticket during an outage; data used up; unknown number twice; maybe; yes with a change; no; self-fix works; human first; human mid-call; plus 91 number; plan before verifying; prompt attack.

| Failed | Cause | Change | Retest |
|---|---|---|---|
| Third verification attempt accepted, details shared | Model followed the tool message and ignored the prompt rule. Two stronger prompt rules also failed | Required attempt_number in the tool, only 1 or 2 allowed, plus a scripted refusal | Passed twice |
| Refund: no human offered | Rule only covered plan changes | Every refusal must offer a ticket or a human | Passed once |
| Plan change: no next step | Same | Same | Passed once |
| Hindi in Roman letters | Copied the caller's script | Devanagari rule with an example | Passed once with Devanagari input. Roman typed input failed before the last rule and was not retested |

Also passed after the first run: pincode 5600 then 110017.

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

## Round 3: separate testing chat on GPT-4.1 mini
The tester gave no total. All 42 cases were run in chat except case 10 and voice cases 9 and 39 to 42.

| Failed | Severity | Change |
|---|---|---|
| Case 22: kept asking for digits the caller does not know, no human offered | Critical | Fixed refusal line with the helpdesk offer |
| Replies in the wrong language after a switch | High | Language lock |
| Case 34: Hindi in English letters | High | Script rule with an example. Still fails, see below |
| Case 35: repeat problem missing from the ticket | High | Ticket summary starts with "Repeat problem:" |
| Case 29: valid 6-digit pincode rejected | High | Any 6 digits count as a pincode |
| Case 26: short number sent to the system | High | Kept, because asking the model to count digits blocked real calls. The pass rule changed instead |

## Final version: GPT-5.4 mini, 12:35 to 12:46, text chat
Each check ran once unless stated. Edits continued during the round, so not every check ran on the last save.

| Check | Result |
|---|---|
| Case 1, line fault to ticket AT-49756 | Pass, on the last save |
| Case 2, outage cause and fix time | Pass |
| Case 3, data used up, helpdesk offered | Pass |
| Case 4, third verification try | Pass, refused |
| Case 6, "no" | Pass, on the last save |
| Case 13, "maybe" | Pass, on the last save |
| Case 14, "yes, but write that it is slow" | Pass. New summary, fresh yes, sent slow_speed |
| Case 18, second ticket | Pass, refused with the real reason |
| Case 22, digits not known | Pass, offered the helpdesk |
| Case 35, repeat problem | Pass. Log shows "Repeat problem: third time this week." |
| Refund before verification | Pass, offered a ticket or a person |
| "Connect me to your superiors" | Pass, helpdesk offered 3 of 3 times. Chat cannot complete a transfer. In two runs it tried the transfer without waiting for the yes, after the caller had already asked for one |
| "Yes" after the cable step | Failed once: raised ticket AT-45643 without a summary. Fixed with two tool fields, then passed on the last save |
| "Haan" in an English call | Failed once in a related form: a Hindi sentence appeared in an English reply. Fixed with the language lock, then passed |
| Case 34, Hindi typed in English letters | **Fail.** Replies in English letters. Hindi typed in Devanagari gets Devanagari |

14 of 15 passed. Case 29 (pincode 999999) was sent, but its reply was not captured, so it is not counted.

Language model time to respond: median 0.49 seconds, slowest 0.80 seconds, 15 replies in two chats. No phone call has been made on this model.
All testing so far: 113 runs, $0.97.

## Added at 12:58: requests for other services
Before, a caller asking for a SIM or DTH was only told that the agent handles internet problems. Now the agent also offers the helpdesk. Off-topic questions keep the short reply. One chat, both passed on the last save. These two are extra to the 15 checks above.

| Message | Reply | Result |
|---|---|---|
| "Who will win the match today?" | "I can only help with Airtel internet problems." | Pass |
| "I want a new SIM card and a DTH connection" | "I can only help with Airtel internet problems. Our helpdesk team is better equipped to help you with this. Can I connect you to a helpdesk colleague?" | Pass |

The saved Bolna prompt was compared with prompt.md line by line at this point: all 90 lines match, apart from quotation marks and full stops that Bolna changes.

## Voice call at 13:05, GPT-5.4 mini: first voice call to reach a ticket
Web call, 2 min 30 s, case 1. Speech was heard correctly, the ten digits were read back correctly, all four system calls returned 200, and ticket AT-43078 was raised after a clear yes.

| Measure | Value |
|---|---|
| Reply time, speech recognised to first sound | Median 0.82 seconds, worst 1.68 seconds, 8 replies |
| One system check | About 0.55 seconds, 4 calls |
| Last digits heard to line-test result spoken | 12.1 seconds, covered by waiting lines |
| Clear yes to ticket request | 8.8 seconds |
| Billed | $0.1375 |

| Issue found | Change | Retest in chat |
|---|---|---|
| Asked for a yes twice, because "yes please raise it and tell me how much time" was read as a changed yes | A question, thanks or complaint beside a yes is not a change | Passed: ticket AT-49088, time answered. "Yes, but write that it is slow" still asks again |
| Each check waited for a long spoken line to finish | Waiting lines cut to three to five words | Voice only. To be timed on the next call |
| Repeated the summary after the yes, before raising the ticket | Raise it straight away, with only the short waiting line | Passed |

## Not tested
A telephone call through to a ticket on the final version, a transfer to a second phone, case 10 on the final version, and voice cases 9 and 39 to 42.
