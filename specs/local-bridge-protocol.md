# Local Bridge Protocol

All companion IPC and local HTTP endpoints between the host runtime and the renderer/plugins must follow strict loopback isolation:

1. **Loopback Only**: Bind strictly to `127.0.0.1` (never `0.0.0.0`).
2. **Optional Token Authentication**: Requests may require `X-Pet-Local-Token: <ephemeral-token>` generated at startup.
3. **Ephemeral Payloads**: Screen frames and STT audio buffers are processed in volatile memory only and discarded immediately after inference.
4. **Visual State Indicator**: Any active listening or processing request must transition the pet to an obvious visual state (such as `thinking` or `talking`).
