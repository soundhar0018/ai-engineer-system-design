# Lab 16: Decide RAG or Fine-Tuning

*Goes with Lecture 67. Pause the video at "Your turn", work here, then compare.*

A law firm wants a contract-drafting assistant that uses its house style, past precedents and rules for each jurisdiction. The partner asks: "Should we fine-tune a model, or use RAG?"

## Facts

| Fact | Value |
|---|---|
| Contracts | 80,000, with weekly additions |
| Jurisdictions | 3 |
| Citations | Lawyers must see the source precedent |
| Access | Some matters are restricted to a team |
| Volume | 500 lawyers × 20 clauses a day |
| Style | A detailed style guide exists |

Assume 6,000 tokens in and 500 out per draft, at $3 per 1M input tokens.

## Your turn

1. Split the request into separate needs.
2. Choose a technique for each need and give the reason.
3. Draw the architecture.
4. How do you evaluate it?
5. Prompting alone gives 94% valid citations, 88% usable drafts, 79% style compliance and no leaks. What next?
6. The partner insists: "Fine-tune on all 80,000 contracts anyway."

## Check yourself

- [ ] I split the problem before choosing a technique
- [ ] I never put restricted knowledge into model weights
- [ ] I tried prompting before tuning
- [ ] I answered the partner with risks and evidence

## Model answer

Watch the rest of Lecture 67, or open the worksheet PDF in that lecture's **Resources** on Udemy.
