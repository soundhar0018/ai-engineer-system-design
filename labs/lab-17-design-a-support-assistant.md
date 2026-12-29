# Lab 17: Design a Support Assistant

*Goes with Lecture 74. Pause the video at "Your turn", work here, then compare.*

**Timed mock, 45 minutes.** "Design an AI support assistant for a telecom company, for chat and phone." The twist is voice. Work alone, speak aloud, then compare.

## Facts

What the interviewer tells you when you ask:

| Question | Answer |
|---|---|
| Size | 12M subscribers, 200,000 contacts a day, 60% by phone |
| Top reasons | Billing, plans, roaming, network, SIM |
| Plan changes | Allowed after confirmation |
| SIM swap | Identity check and a human |
| Voice | Must start speaking within about 1 second |

## Your turn

1. **Clarify and estimate (10 min).** Assume 6 turns a call, 4 turns a chat, 3,000 tokens in and 150 out per turn. Turns a day? Peak per second at 4× the average?
2. **Design (10 min).** Draw chat and voice. What do they share?
3. **Deep dive (15 min).** How does the assistant start speaking within about a second? Write a latency budget.
4. **Evaluate and risks (10 min).** Which metrics are specific to voice? Which actions must the model never take?

## Check yourself

- [ ] Voice requirements clarified
- [ ] Turns and tokens estimated
- [ ] Streaming speech-to-text and text-to-speech in the design
- [ ] Latency budget with numbers
- [ ] SIM-swap fraud covered

## Model answer

Watch the rest of Lecture 74, or open the worksheet PDF in that lecture's **Resources** on Udemy.
