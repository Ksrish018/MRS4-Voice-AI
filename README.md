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
| Caller asks for a human | Two-line summary, then Transfer Call |

## Stack and why
| Layer | Choice | Why | Rejected |
|---|---|---|---|
| Platform | Bolna, cascaded | Each part can be checked in the logs | |
| Language model | GPT-4.1 mini, temperature 0.2 | Sent the right values in every log checked | Gemma 4 changed a digit in a phone number. GPT-6 Luna, with reasoning off, reported a failure before it had the number |
| Speech to text | Deepgram nova-3 (English), Bolna Syl (Hindi) | Bolna's defaults for each language | |
| Voice | ElevenLabs Turbo v2.5, Tripti | Customer-care voice for English | |

## Tools
| Tool | Method | Filler line | If it fails |
|---|---|---|---|
| verify_account | GET | "Thank you. One moment while I check your account." | Try once more, then a human |
| check_outage | GET | "Let me check for any network issue in your area." | Try once more, then a human |
| run_line_test | POST | "I am running a quick test on your line. This takes a moment." | Try once more, then a human |
| raise_ticket | POST | "I am raising a ticket for our technical team now." | Never repeated. No ID given, human offered |
| Transfer Call | Bolna built-in | "I am connecting you to our helpdesk team now. Please stay on the line." | Not tested by phone yet |

The spoken failure line is: "Sorry, our system is not responding right now."

## Guardrails and proof
Case numbers refer to [tests/eval_set.md](tests/eval_set.md).

| Rule | Case | Result |
|---|---|---|
| At most two verification attempts, then nothing is shared | 4 | Failed first, passed twice after the fix |
| No ticket without a clear yes | 6, 13, 14 | 6 and 13 passed. 14 failed in separate testing, then passed once after the fix |
| No details before verification | 20, 21 | Passed |
| Outage or no data left: no line test | 2, 3 | Passed |
| A failed check is admitted, nothing is invented | 10 | Passed on an earlier prompt and model. To be repeated |

Four tool fields are guardrails and are not sent to the API. `attempt_number` makes the model count its own attempts, and only 1 or 2 is allowed. `mobile_by_position` makes it write out each digit instead of counting. `latest_caller_message` and `plain_yes_no_changes` make it check the caller's exact words before raising a ticket. `check_tools.py` flags them as "collected but never sent", which is expected.

## Results
- First full run: 15 of 19 text cases passed. All four failures were fixed and passed a retest. A separate testing chat then ran 13 cases: 11 passed and 2 Critical cases failed. Both were fixed and passed one retest each. 29 cases, including all voice cases, are not tested yet.
- Text reply time: median 1.1 seconds, slowest 4.4 seconds, over 24 replies. On the phone: median 0.73 seconds, slowest 0.98 seconds, over 11 replies, from speech recognised to first sound. The end-of-speech pause adds about 0.6 seconds. System checks are not yet timed by phone.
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
- The first two phone calls were blocked because the agent miscounted a correct 10-digit number. This is fixed and passed in chat with numbers as spoken words. Next: repeat by phone through to a ticket.
- A phone transfer was started by the agent, and Bolna logged success, but it went to the same phone as the caller. Next: test it with a second phone.
- The two-attempt limit sits in the prompt and the tool. Next: enforce it in the API as well.
- Hindi typed in Roman letters got Roman replies in earlier tests and was not retested. Devanagari input passed.
- Bolna plans to retire GPT-4.1 mini on 31 December 2026. Next: pass the same eval set on a replacement.
- No fallback model or voice is set up. Next: add them through the Bolna API.
