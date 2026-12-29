# Lab 15: Build a Fine-Tuning Dataset

*Goes with Lecture 66. Pause the video at "Your turn", work here, then compare.*

A logistics company receives thousands of messy shipping emails a day. A large model extracts the shipment ID, issue type and requested action well, but costs too much. Build the dataset to train a small model.

## Facts

| Fact | Value |
|---|---|
| Volume | 30,000 emails a day |
| Languages | English, Spanish, Portuguese |
| Issue types | 12 |
| History | 200,000 emails with agent notes |
| Output | Strict JSON |

Emails contain names, addresses and phone numbers. Large model with a long prompt: 2,500 tokens an email at $3 per 1M. Tuned small model: 400 tokens an email at $0.30 per 1M.

## Your turn

1. Where do the labels come from? Weigh agent notes, large-model labels and experts.
2. Write one training record.
3. Design the cleaning steps.
4. "Delayed" is 40% of the data and "customs" is 2%. What do you do?
5. How do you split the data without leakage?
6. How do you evaluate, and what is the daily saving?
7. The interviewer asks: "Isn't it risky to train on another model's labels?"

## Check yourself

- [ ] Experts reviewed a sample and labeled the hard cases
- [ ] I split by sender and by time, not at random
- [ ] I measured each class, not only the average
- [ ] I checked the terms for training on another model's output

## Model answer

Watch the rest of Lecture 66, or open the worksheet PDF in that lecture's **Resources** on Udemy.
