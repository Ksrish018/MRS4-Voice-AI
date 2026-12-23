# Bolna settings

| Tab | Setting | Value | Why |
|---|---|---|---|
| Agent | Voice engine | Cascaded | Each step can be checked |
| Agent | Default language | English, with Hindi added | Starts in English, moves to Hindi when asked or detected |
| Intelligence | Model | openai, gpt-5.4-mini | Bolna retires gpt-4.1-mini on 31 December 2026. Same Standard rate, $0.06 a minute |
| Intelligence | Reasoning effort, verbosity | Low, Low | Short replies. Bolna fixes temperature at 1 for this model |
| Intelligence | Tokens per reply | 700 | Room for reasoning and Devanagari |
| Languages | English speech to text | Deepgram nova-3 | |
| Languages | English voice | ElevenLabs Turbo v2.5, Tripti - Data-Trained Customer Care | |
| Languages | Hindi speech to text | Bolna Syl | |
| Languages | Hindi voice | ElevenLabs Turbo v2.5, Tripti - Calm and Clear | |
| Languages | English keywords | Airtel, Xstream Fiber, account number, last four digits, router, fiber box, green cable, outage, ticket, technician | |
| Calling | Noise cancellation | On, 85% | |
| Engine | Endpointing | 600 ms | Callers pause while reading long numbers. Was 400 ms |
| Engine | Linear delay | 400 ms | |
| Engine | Words before interrupting | 2 | |
| Engine | User online check | After 10 seconds | |
| Engine | Hangup on silence | 30 seconds | Time to check the cable |
| Engine | Total call timeout | 600 seconds | |

## Welcome message
Hello, this is Asha, the AI assistant for Airtel internet support. This call is recorded. What is happening with your internet today?

## Hangup prompt
You decide whether this support call is complete. It is complete only if one of these is true:
1. The agent has given the final next step, asked if there is anything else, and the caller said no or goodbye.
2. The caller clearly says goodbye or says they want to end the call.
3. It is a wrong number, or the caller does not want to talk.

It is not complete if the agent asked a question and is waiting for the answer, a tool is running, the caller is trying a fix or checking a cable, a ticket ID has not been read out yet, a transfer to a human was requested or offered, or the caller only said thank you, okay, haan or theek hai in the middle of the task. If unsure, it is not complete.

## Transfer Call
Description: Transfer the call to a human Airtel support colleague. Use it when the caller asks to talk to a human, at any point and even before verification, or accepts your offer of a human after verification failed twice, a tool failed twice, a recharge is needed, or you cannot help. Before using it, say a two sentence summary: who is calling and the issue, then what was checked. Do not use it when the caller only wants a ticket or a technician visit, use raise_ticket for that.

Destination: a number you can answer, with country code.
