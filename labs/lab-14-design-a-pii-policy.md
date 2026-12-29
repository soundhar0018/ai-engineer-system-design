# Lab 14: Design a PII Policy

*Goes with Lecture 60. Pause the video at "Your turn", work here, then compare.*

A telecom company is buying Nova Assist and sends an 80-question security review. The key question: "Describe how personal data is handled at each stage." Design the policy.

## Facts

- Customers in India and the EU, processed in their own region
- Conversations contain names, phone numbers, addresses, account numbers and sometimes card numbers
- The assistant covers account status, bills and technician visits
- Raw conversations are kept for 30 days
- Data is deleted on request

## Your turn

1. Sort the data into three tiers with one rule per tier.
2. What happens to a message before it reaches the model? What do tools return?
3. Rules for the model provider, the output and the logs?
4. What may go into memory and caches?
5. A customer asks for deletion. Where does the request go?
6. How do you prove all this to the buyer? Which risk remains?
7. The buyer says: "No personal data may ever reach the model."

## Check yourself

- [ ] Every stage has a rule: input, tools, provider, output, logs, memory, cache
- [ ] Tools return only the fields that are needed
- [ ] Deletion reaches every store
- [ ] I was honest about what detection can miss

## Model answer

Watch the rest of Lecture 60, or open the worksheet PDF in that lecture's **Resources** on Udemy.
