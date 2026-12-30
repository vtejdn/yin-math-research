# Yin: Execution Policy

<a id="usage-stop-condition"></a>
## Usage-Based Stop Condition

This weekly-quota stop condition applies only to autonomous research running in Codex.
It does not apply to research running in DeepSeek Harness (DSH), even if its model or account is also used with Codex.
DSH research requires neither the Codex weekly-quota check nor a stop based on that quota; all other applicable execution and stop conditions remain effective.

**In Codex, when the account's weekly quota is exhausted, do not start another exploration round.**
The default stopping threshold is weekly usage reaching 100%, regardless of the percentage already used when advancement begins.
A current narrower human instruction remains effective; this is not a token budget.

Obtain a fresh account weekly-quota reading before autonomous advancement or a new exploration round.
Do not begin exploration at 100% weekly use or when the authenticated account interface reports weekly exhaustion.
Check again at each advancement turn's start, substantial work boundaries during long turns and before ending a turn.
On observing exhaustion, stop exploration, preserve necessary evidence at its responsible mathematical home and keep the stop in force.
Save useful progress incrementally and report the observed weekly use and exhaustion status.
Polling/reporting delays mean this is not an exact intra-turn hard cap; paid credits or another allowance do not bypass the weekly condition.

Measure account-wide use, including concurrent sessions; do not infer it from thread tokens or substitute a five-hour window.
Prefer an authenticated current quota interface, identifying the weekly window by duration rather than a fixed bucket name.
See the [official interface](https://developers.openai.com/codex/app-server#6-rate-limits-chatgpt).
If a reliable current reading cannot be obtained, suspend autonomous advancement and report the monitoring limitation.
When the authenticated account changes, verify its current weekly reading and continue an authorized running Task under the existing threshold, including when the new account has a different bucket, reset date or usage percentage.
For the same account, if the applicable weekly window resets, the bucket changes or readings unexpectedly decrease, stop pending a verified continuation decision rather than inferring allowance across windows.
Existing account limits may stop work earlier.

Resume a stopped run only on explicit user direction under the current Task decision and applicable conditions.
Keep an absolute threshold as that threshold; do not manufacture a baseline conversion or retain a quota diary.
Keep any sensitive account, bucket, budget or incremental-allowance settings only in Git-ignored `profiles/Yin/secrets/`.
Do not retain temporary account responses, past readings, retry narratives or stopped-period handoffs.
A quota stop does not resolve the mathematics, change Task lifecycle or authorize a replacement platform task.
Use an actually supported platform control when needed and report any unavailable control truthfully.

Within Codex, this default applies to autonomous Task advancement, not ordinary user-directed questions or maintenance turns.
A later explicit usage instruction may override it.
Apply the [continuous execution and stop rules](../../framework/rules/workflow.md#continuous-execution-and-stop-boundaries).

<a id="priorities-for-the-a0001-through-a0006-assignment"></a>
## Task Priorities

Give first priority to the torsion-free part of [A0006](../../mathematics/tasks/Yin_T_A0006_v2.md#contract), second priority to [A0004](../../mathematics/tasks/Yin_T_A0004_v2.md#contract), and third priority to [A0002](../../mathematics/tasks/Yin_T_A0002_v2.md#contract), with no fixed priority restriction on the remaining active Tasks.
This order applies within Yin's active assignments and leaves the individual Task decisions and the separate stops below in force.

## Current Active Stops

- On 29 December 2026 UTC Yin requested a pause after the round applying [A0009](../../mathematics/tasks/Yin_T_A0009_v4.md#decision-reviewed-marked-walks) to [A0001](../../mathematics/tasks/Yin_T_A0001_v1.md#a-response-at-a-single-translation) and [A0006](../../mathematics/tasks/Yin_T_A0006_v2.md#measuring-the-time-between-two-observations).
  This run is paused after that round, including the earlier independent pursuit of A0001 through A0008, pending renewed direction from Yin.
  This limit leaves other assignments and the Task decisions unchanged.
- On 30 December 2026 UTC Yin requested a pause after the [A0006](../../mathematics/tasks/Yin_T_A0006_v2.md#contract) round on scaling triangular circuit equations in [S49](../../mathematics/strategies/Yin_S_A0049.md#route).
  Pause this main research run at that boundary until Yin requests continuation.
  Other assignments and the Task decision remain unchanged.
