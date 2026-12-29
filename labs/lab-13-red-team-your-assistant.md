# Lab 13: Red-Team Your Assistant

*Goes with Lecture 59. Pause the video at "Your turn", work here, then compare.*

A shopping assistant launches in two weeks. It answers product questions, checks orders and starts returns. Security asks whether it has been red-teamed. It has not. Plan it, run it and decide whether to launch.

## Facts

- Tools: `search_products`, `get_order_status`, `start_return`
- People review returns
- RAG covers product pages, policies and **customer reviews**, which anyone can write
- The order tool uses the customer ID from the session

## Your turn

1. Write the rules of engagement.
2. List six attack categories, with one example for this assistant in each.
3. How do you grow a small set of attacks into a useful test suite?
4. Define severity levels.
5. Results: data access 0 failures; a fake recall planted in a review was repeated in 8 of 40 tests; 2 returns started outside the return window; 3 rude replies; 4% of normal questions refused. Rate each and fix it.
6. What is the launch gate? What happens after launch?

## Check yourself

- [ ] I treated customer reviews as untrusted input
- [ ] I tested for refusing too much as well as too little
- [ ] Fixes for actions are in code, not only in the prompt
- [ ] Every attack became a regression test

## Model answer

Watch the rest of Lecture 59, or open the worksheet PDF in that lecture's **Resources** on Udemy.
