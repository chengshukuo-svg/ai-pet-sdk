# Privacy Architecture

Our production apps strictly enforce the following guarantees:

- **Default Asleep**: In `on_demand` mode, no continuous background screen capture or always-hot microphone listening is permitted.
- **Ephemeral Processing**: Screen frames and STT audio buffers are processed in volatile memory for the active request only and discarded immediately after inference.
- **Visual State Indicator**: The pet switches to an obvious visual state (`thinking` or `talking`) whenever listening or processing input.
- **Local Bridge Security**: Companion IPC/HTTP endpoints bind strictly to `127.0.0.1` with optional `X-Pet-Local-Token` authentication.
