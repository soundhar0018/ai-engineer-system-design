# Lab 2: Design a Prompt Test Suite

*Goes with Lecture 16. Pause the video at "Your turn", work here, then compare.*

A healthcare customer uses NovaMind's HR helper for its staff. A prompt update made it quote the wrong leave policy. The customer says: "We need confidence before your next update." Design the test suite.

## Facts

- Answers come from policy documents and must cite the policy
- Never gives medical advice
- Disputes go to a human
- Three regions with different leave rules
- Answers stay under 150 words
- Assume 3,000 tokens per test case and $1 per 1M tokens

## Your turn

1. Design a golden set. Which buckets, and how many cases in each?
2. Which checks run on each answer? Split them into code checks, reference checks and LLM-judge checks.
3. Set the release gates. Which must be perfect?
4. What does one run cost, and how often do you run it?
5. The suite passes. How do you roll out the change?

## Check yourself

- [ ] One bucket targets the exact failure that happened
- [ ] Safety gates are absolute, quality gates allow a small drop
- [ ] I validated the judge against human labels
- [ ] An offline pass is not the end: I planned a gradual rollout

## Model answer

Watch the rest of Lecture 16, or open the worksheet PDF in that lecture's **Resources** on Udemy.
