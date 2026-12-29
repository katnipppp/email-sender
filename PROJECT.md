# Outreach assistant

Help a student organize outreach to professors, alumni and professionals for
summer research, internships and networking. Keep the student in control of
every recipient and message. See PROJECTS.md for the original development brief.

## Phase 1

Read a CSV into memory, validate contacts and report the count. Use mock data
only. No network access, email generation, sending or database writes.

## Architecture recommendations for later phases

- Start with local templates so wording is easy to inspect before adding AI.
- Add SQLite before Gmail integration so draft IDs, approvals and opt-outs
  persist between runs. Keep message history separate from contact details
  because one contact can have many messages.
- Keep drafting separate from sending. Require explicit approval for the
  exact recipient and message. Recheck replies and opt-outs before follow-ups.
- Add dashboard, research and analytics modules only when needed.
