# Section 5 answers, in the author's words (prompt 39)

Sent at 2026-12-06 03:15:43 UTC to Claude Code, in answer to the four questions the brief asks
README section 5 to cover. Reproduced exactly as sent.

---

I would have started with one complete workflow so I could test the idea early. For the Grow-On-Demand feature, I’d have designed the PostgreSQL tables, written the FastAPI endpoints, and connected them to a simple React screen. Once that worked, I’d have moved on to notifications and analytics.


AI helped me turn a long specification into ten build phases that I completed in ten days. It was especially useful to have a second model review the work. It spotted a test the first model had missed.


Keeping track of what had actually changed was harder. Antigravity reviewed and edited the wrong copy of Farm2Local. I then had to check which changes had made it into the copy I was using.

I learned to check the app from the user’s point of view. Every test passed, but the notifications page still had an outdated subtitle. I only noticed it in a screenshot. Next time, I’ll walk through each feature myself and read what’s on the screen before I call it finished.
