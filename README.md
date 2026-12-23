# Airtel internet support voice agent

A voice agent that answers "my internet is not working" calls. It verifies the caller, checks data left, area outages and the line, then gives one clear next step. It raises a ticket only after a clear yes, and hands over to a human when the caller asks, when verification fails twice or when a system check fails twice.

Built by Srish Kulkarni, Section A, for the Mesa School MRS 4 examination, 23 December 2026. Case study with mock data. Not affiliated with or endorsed by Airtel.

## Try it
- Agent ID: `de3be703-5fa8-4e30-91c1-5f327067d980` (Bolna)
- Call link: in the submission form
- Pitch deck: https://claude.ai/artifact/3gDXFoz1mfTq3bKnNTYcNX

| Mobile | Last 4 | What you will hear |
|---|---|---|
| 9100000204 | 3388 | Line fault, one self-fix, then a P2 ticket |
| 9100000201 | 4821 | Area outage, with the cause and fix time |
| 9100000202 | 1137 | Data used up, with an offer of a human |

Any other number is not in the mock data, so the agent asks once more and then offers a human.

## Components map
```mermaid
flowchart LR
  caller([Caller]) -->|audio| stt
  subgraph bolna [Bolna: voice and brain]
    stt[Speech to text] --> llm[Language model, prompt and guardrails]
    llm --> tts[Text to speech]
    llm <--> tools[4 custom tools]
    llm --> transfer[Transfer Call]
  end
  tts -->|audio| caller
  tools <-->|JSON over HTTPS| api
  subgraph api [Mesa sandbox API: the facts]
    verify[verify_account] ~~~ outage[check_outage] ~~~ line[run_line_test] ~~~ ticket[raise_ticket]
  end
  transfer -->|after a two-line summary| human([Human team])
  bolna --> logs[(Call History)]
```

## Call flow
Verify, then data left, then outage, then line test, then self-fix, then ticket. The agent stops at the first cause it finds.

| If | Then |
|---|---|
| Details do not match | Ask once more. Second failure: share nothing, offer a human |
| Data is used up | Say so with the plan date, offer a human. No outage check or line test |
| Outage in the area | Give the cause and fix time. No line test. Ticket only if asked |
| Line fault | Read the self-fix. Still down: ticket with the recommended priority |
| Caller asks for another Airtel service, such as a SIM or DTH | Say it only handles internet problems, offer the helpdesk |
| Caller asks for a human, a manager or a senior | Two-line summary, then Transfer Call |

## Stack and why
| Layer | Choice | Why | Rejected |
|---|---|---|---|
| Platform | Bolna, cascaded | Each part can be checked in the logs | |
| Language model | GPT-5.4 mini, low reasoning | Passed 14 of 15 final checks, at the same $0.06 a minute | Gemma 4 changed a digit in a phone number. GPT-6 Luna, with reasoning off, reported a failure before it had the number. GPT-4.1 mini worked, but Bolna retires it on 31 December 2026 |
| Speech to text | Deepgram nova-3 (English), Bolna Syl (Hindi) | Bolna's defaults for each language | |
| Voice | ElevenLabs Turbo v2.5, Tripti | Customer-care voice for English | |

## Tools
| Tool | Method | Filler line | If it fails |
|---|---|---|---|
| verify_account | GET | "One moment please." | Try once more, then a human |
| check_outage | GET | "Checking your area now." | Try once more, then a human |
| run_line_test | POST | "Now testing your line." | Try once more, then a human |
| raise_ticket | POST | "Raising it now." | Never repeated. No ID given, human offered |
| Transfer Call | Bolna built-in | "I am connecting you to our helpdesk team now. Please stay on the line." | Not tested by phone yet |

The spoken failure line is: "Sorry, our system is not responding right now."

## Guardrails and proof
Case numbers refer to [tests/eval_set.md](tests/eval_set.md).

| Rule | Case | Result |
|---|---|---|
| At most two verification attempts, then nothing is shared | 4, 22 | Failed first, passed after the fix and on the final version |
| No ticket without a clear yes | 1, 6, 13, 14, 18 | All passed on the final version. 14 failed in earlier testing |
| A yes to another question is not consent | Added case | Failed once, then passed after two new tool fields |
| Stay in the caller's language | 33, 34, added case | English calls stay in English. Hindi typed in English letters still fails |
| No details before verification | 20, 21 | Passed |
| Outage or no data left: no line test | 2, 3 | Passed |
| A failed check is admitted, nothing is invented | 10 | Passed on an earlier prompt and model. To be repeated |

Six tool fields are guardrails and are not sent to the API. `attempt_number` makes the model count its own attempts, and only 1 or 2 is allowed. `mobile_by_position` makes it write out each digit instead of counting. `latest_caller_message` and `plain_yes_no_changes` make it check the caller's exact words before raising a ticket. `your_last_message` and `last_message_asked_to_raise_ticket` make it check that the yes answered the ticket question. `check_tools.py` flags them as "collected but never sent", which is expected.

## Results
- First full run: 15 of 19 text cases passed. All four failures were fixed and passed a retest. A separate testing chat then ran 13 cases: 11 passed and 2 Critical cases failed. Both were fixed and passed one retest each. A third round found one Critical and five High issues, now changed in the prompt and tools. On the final version, 14 of 15 checks passed. Of the 42 cases, 36 have been run at least once; case 10 is due again and five voice cases have not been run.
- Text reply time: median 1.1 seconds, slowest 4.4 seconds, over 24 replies. On the phone: median 0.73 seconds, slowest 0.98 seconds, over 11 replies on the earlier model, from speech recognised to first sound. The end-of-speech pause adds about 0.6 seconds. On the final model, one full web call took 2 minutes 30 seconds and reached a ticket: median reply 0.82 seconds, worst 1.68 seconds, over 8 replies.
- Estimated cost: ₹16.60 a call, or ₹46.60 including calls passed to a human, against ₹75 for a human call.

Details: [test log](tests/test_log.md) and [one-pager](docs/one_pager.md).

## Set it up yourself
1. In Bolna, open Agent Studio and choose Build from scratch.
2. Paste [prompt.md](prompt.md) into the Canvas.
3. Apply [settings.md](settings.md), tab by tab.
4. In Tools, choose Write manually and paste each file from `tools/`. Replace `<SANDBOX_KEY>` with your key.
5. Add Transfer Call with a number you can answer.
6. Save, then run [tests/eval_set.md](tests/eval_set.md) in Chat with agent.

## Known limits and next fixes
- The first two phone calls were blocked because the agent miscounted a correct 10-digit number. This is fixed and passed in chat with numbers as spoken words. A web call has since reached a ticket. Next: repeat over the telephone network.
- A phone transfer was started by the agent, and Bolna logged success, but it went to the same phone as the caller. Next: test it with a second phone.
- The two-attempt limit sits in the prompt and the tool. Next: enforce it in the API as well.
- Hindi typed in English letters still gets English letters back. Devanagari input passes. Next: check it by phone, where Bolna Syl writes the Hindi.
- The final model, GPT-5.4 mini, has had 15 chat checks and one full voice call. Next: a telephone call, then run the full eval set on it, Critical cases twice.
- No fallback model or voice is set up. Next: add them through the Bolna API.
