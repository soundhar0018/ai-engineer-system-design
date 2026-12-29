# Lab 9: Design Tools for a Travel Agent

*Goes with Lecture 45. Pause the video at "Your turn", work here, then compare.*

A consulting firm wants an agent for requests such as "Book me to Singapore next Tuesday, back Friday." It must search, follow the travel policy and book. Design the toolset.

## Facts

- One provider API covers flights and hotels
- Flights under 6 hours are economy; hotels have a price cap
- Anything over policy needs a manager's approval
- Profiles hold the home airport and loyalty numbers
- Never book without the user's confirmation
- Free cancellation within 24 hours

## Your turn

1. List the tools. Separate reads, writes and high-risk actions.
2. Write the parameters for `search_flights`. How do you stop bad inputs?
3. Give each tool a risk tier and a safeguard.
4. Write three error messages that help the model take the next step.
5. Trace the calls for the Singapore request.
6. The interviewer asks: "Why not one `book` tool?"

## Check yourself

- [ ] Identity comes from the signed-in session, not from the model
- [ ] Policy is enforced in code, not only in the prompt
- [ ] Bookings carry an idempotency key
- [ ] Errors say what happened and what to do next

## Model answer

Watch the rest of Lecture 45, or open the worksheet PDF in that lecture's **Resources** on Udemy.
