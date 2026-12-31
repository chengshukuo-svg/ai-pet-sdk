/**
 * Example Custom Action Plugin for AI Pet SDK
 */
export function onAssistantAction(action, payload) {
  if (action === "reminder_set") {
    return { ok: true, message: `Reminder scheduled: ${payload?.label || "Break time"}` };
  }
  return { ok: false };
}
