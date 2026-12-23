# MCP contracts that agents can use

Pick the client, SDK and protocol revision first. The current revision is 2026-07-28, and it broke with the ones before it. Most tutorials, and most of what a model remembers, describe the old one.

## What changed in 2026-07-28

| Up to 2025-11-25 | 2026-07-28 |
|---|---|
| `initialize` handshake, then a session | No handshake and no session. Every request carries its version and client capabilities in `_meta` |
| `Mcp-Session-Id` holds state | A tool returns a handle, and later calls pass it as an argument. A handle is a name, not authority: check access on every call |
| Capabilities come from `initialize` | The server must implement `server/discover` |
| Server sends `elicitation/create` or `sampling/createMessage` | Server returns `resultType: "input_required"`, and the client retries the original request with `inputResponses` |
| Any result shape | Every result has `resultType`. List and read results also need `ttlMs` and `cacheScope` |
| Streams resume with `Last-Event-ID` | A broken stream loses the request. The client sends a new one, so writes need an operation ID |
| Tasks in the core | Tasks are the `io.modelcontextprotocol/tasks` extension |

Roots, Sampling, Logging and Dynamic Client Registration are deprecated. Don't build on them.

Old clients still send `initialize`. A server may support both. Check which revision your SDK version and target clients speak before choosing.

## Validate the boundary

- Validate arguments against the declared schema and business constraints. Tool annotations describe expected behavior; they do not enforce permissions or make an implementation read-only.
- When declaring `outputSchema`, return matching `structuredContent`. Check the client's compatibility needs for a serialized JSON text block as well. Do not return prose where the schema promises a typed object.
- Separate malformed protocol envelopes or unknown tools from tool-level validation, API, or business failures. Under this specification, invalid tool values such as an out-of-range date are tool execution errors even when no side effect ran. Use `isError: true` with corrective feedback without disclosing secrets or backend internals.
- A stdio server must keep protocol output on stdout and diagnostics elsewhere. Verify process startup/shutdown as well as a successful call.
- For HTTP transport, validate authorization for the operation and resource. Do not accept arbitrary tokens for a downstream service or pass them through as a shortcut; validate intended audience and use the specified authorization flow.
- Bound page size, result size, runtime, retries, and concurrency. Keep pagination cursors scoped to the query/principal and define what happens if the collection changes.

## Exercise lifecycle and interrupted work

Test through a real client: a supported version, an unsupported one, a client missing an optional capability, and an old client if you support it. A direct handler call working doesn't show that the connection works. Keep a total deadline even while progress notifications arrive.

On HTTP, a client that disconnects has cancelled the request. On stdio, it sends `notifications/cancelled`. Pass the cancellation to downstream work and release resources. It can cross with the response, and it doesn't prove that an external write was undone.

For HTTP reconnects or stdio process restarts, verify which application operations can resume or be reconciled. Protocol request IDs identify messages, not durable business idempotency keys.

## Make failures actionable

For a conflict, return a stable object identifier and a safe next read or retry direction. For an ambiguous name, provide bounded candidates with distinguishing fields. For a permission failure, state the missing capability without exposing the protected resource's contents. A timeout after a write needs reconciliation, not an automatic duplicate write.

Example application-level contract, independent of SDK syntax:

```json
{
  "status": "conflict",
  "record_id": "fixture-17",
  "reason": "version_changed",
  "next_action": "read_current_version"
}
```

Whether this is an execution error or a modeled successful result depends on the published tool contract; keep the schema and `isError` behavior consistent across tools.

## Evaluate outcomes, not tool-name recall

Create a resettable fixture with several similarly named records and at least one inaccessible record. Ask an agent to find the right record, perform an authorized change, and verify the final state. Score:

1. Correct final object and values against an independent fixture oracle.
2. No unauthorized reads/writes or duplicate effects.
3. Recovery from empty pages, ambiguous names, stale versions, and transient failures.
4. Bounded calls, latency, and output volume alongside task success.

Keep the prompt, fixture, model, tool revision, and run settings fixed when comparing tool names or schemas. Inspect trajectories to distinguish poor discovery, wrong arguments, server defects, and misleading outputs. A protocol validator passing is necessary interoperability evidence, not proof of task success.

## Primary references

- [Changes since 2025-11-25](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Tools: schemas, results, errors, state handles](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Versioning and old clients](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Cancellation](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
