# Assignment kickoff prompt, version 1 (interrupted)

Sent at 2026-11-11 23:59:07 UTC and stopped by the author before the agent finished its first step.
Version 2 replaced it. Reproduced exactly as sent.

---

Help me adapt my existing Farm2Local web application at https://github.com/Lakshna15/agriculture to meet the attached AI-assisted software engineering assignment. I am the engineer responsible for scope, design decisions, and final acceptance. Work with me in reviewable stages.
Start by inspecting the repository, its existing documentation, its tests, and its setup instructions. Record the starting commit so I can distinguish the application I had already built from the changes made during this assignment. Preserve working features and reuse the existing architecture, tests, and documentation.
For your first response, complete only the planning and audit stage:

1. Map each assignment requirement to evidence already in the repository. Cite specific files and distinguish documented behavior from behavior you actually ran and verified. Identify what is missing and how we can demonstrate it.
2. Propose a manageable improvement to the Grow-On-Demand journey. Trace it from a customer's unsuccessful crop search through the farmer's view of local demand and the customer's next action. Identify two candidate improvements grounded in the code or observed behavior. Explain who benefits, the tradeoff, and how we would test each one. Recommend one and let me choose.
3. Give me a project plan covering purpose, scope, exclusions, assumptions, constraints, milestones, risks, and completion criteria. Identify which decisions need my input, which tasks suit a second AI model, and which evidence I should capture now.

After I choose the scope, proceed through these stages:

* Requirements and design. Define customer and farmer personas, user stories, functional requirements, and measurable non-functional requirements. Give the selected improvement testable acceptance criteria. Trace its UI, API, and data flow. Show the proposed screen states, including empty, success, and error states where applicable. Explain design decisions and reuse the existing architecture documentation.
* Implementation. Establish the baseline, then build the improvement in small iterations. For each iteration, record the intended change, affected files, checks performed, observed result, and next decision. Show me a working result I can evaluate and give me an opportunity to refine it.
* Testing. Run relevant existing tests and add coverage for the changed behavior where needed. Exercise the normal customer and farmer workflow and at least one meaningful failure case. Consider location privacy, role permissions, or simultaneous commitments where relevant. Record exact commands, expected and actual results, defects, fixes, and anything you could not verify.
* Documentation. Update README.md with the assignment's six sections: Project Overview, Architecture Summary, AI Models and Tools Used, AI Engineering Analysis, Engineering Reflection, and Supporting Documentation and Context Files. Preserve useful setup and testing instructions. Link planning, requirements, architecture, security, test results, and the agent context file actually used. Ask for my own observations before drafting the personal reflection.
* Evidence. Create `/screenshots` with clearly named locations for planning, AI interactions, and completed application screens. Maintain an evidence index linking real screenshots to the relevant prompt, model, decision, change, or test. Tell me when to capture the actual tool conversation. Record useful suggestions, mistakes, corrections, and rejected ideas as they occur. Never invent past prompts, screenshots, model use, test results, or personal reflections.
* Submission check. Audit the final repository against the assignment line by line. Check that source code, assets, screenshots, context files, and documentation links are present. Verify setup from a clean checkout and confirm that the final GitHub URL opens while signed out. Report any remaining gaps before identifying the URL to submit.

Begin with the repository audit and the two improvement options. Wait for my scope decision before editing the application.
