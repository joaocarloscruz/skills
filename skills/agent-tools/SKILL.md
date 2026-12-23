---
name: agent-tools
description: Design or build tools an AI agent calls - MCP servers, function schemas, tool descriptions, permissions, errors. Use when building an MCP server or giving an agent the ability to act.
---

# Agent tools

A tool's user is a model that reads the description, guesses the arguments and believes the result. Design for that reader.

## Which tools

- Start from tasks people will ask for, not from the API's endpoints. One `schedule_meeting` beats `list_users`, `list_calendars` and `create_event` when they're always called together.
- If two descriptions could match one request, merge them or sharpen the line between them. Every tool costs context in every session.
- Split reading from writing, so reads can be allowed without a prompt.

## Inputs

- Name fields for what they hold: `user_id`, not `user`. Use enums over free text, and give bounds and defaults.
- Accept the name a person would say, and return candidates with distinguishing details when it's ambiguous. Never pick one silently.
- Take identity from the session. A `tenant_id` from the model is a request, not authority.

## Results

- Return what the next step needs, with names beside IDs. Page and filter by default, and say when something was cut off and how to get the rest.
- Say what is true now: `accepted`, `done`, `failed` or `unknown`. "Queued" isn't done.
- An error tells the model what to do next. "Date must be after today, got 2023-01-05" gets fixed. "Invalid input" gets retried unchanged.

## Writes

- After a timeout the outcome is unknown. Take an operation ID and offer a way to look it up, or the model will send the payment twice.
- Bind to an ID and, if it can change, a version. What the model previewed may not be what's there now. Check on the server, and return a conflict it can recover from.
- Get the person's approval for what's costly or permanent, and show the real target and values. Don't ask again for what they've approved.

## Untrusted text

Web pages, emails and tickets that a tool returns can carry instructions. Mark them as data. Risk is highest when one agent has private data, untrusted content and a way to send things out. Remove one of the three.

## Test it

Give a fresh agent real tasks against data you can reset: similar names, an empty result, a permission error, a stale version, a timeout after the write landed. Score the final state, not whether it called the tool you expected. Then read the transcripts. Repeated calls mean a bad result shape, and wrong arguments mean a bad description.

For an MCP server, read `references/mcp.md`, and take the API from the current spec and SDK docs, not from memory.
