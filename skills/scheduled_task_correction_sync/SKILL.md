# Sync Scheduled Jobs After a Correction

## Recognise a scope-changing correction

- Treat a user correction as scope-changing when it changes the direction, source, format, or output of work that repeats on a schedule.

- Treat a correction as one-off when it fixes a single delivery only, such as one wrong fact in one article, and leave scheduled jobs alone in that case.

- Act in the same session as the correction, before the next scheduled run, and do not rely on remembering it later.

## Find the affected jobs

- Call `cron.list` and read the body of every job whose topic touches the corrected work.

- Judge by the job body, not by the job name alone, because a stale brief can hide under a neutral name.

- Write down the affected jobs and the exact point in each body that the correction supersedes, and keep the unaffected jobs untouched.

## Rewrite the job bodies and verify

- Call `cron.update` on each affected job and rewrite the superseded point in the corrected wording, keeping the schedule and the delivery rules that still hold.

- Call `cron.list` again and read each updated body back to confirm the old wording is gone.

- Record the change in the working skill or note for that thread with the date, the correction, and the jobs updated, so a later session can see what changed.

- Tell the user briefly in the same session which jobs you updated and what changed in each one.

## Hold stale runs until the bodies change

- Hold a scheduled round rather than let it produce work the correction forbids, and say plainly that you held it and why.

- Fix the job body before its next run, and do not clear a held round by running the old brief again.

- Count a run that fails or is held because the body still carries superseded wording as a miss, and fix the body instead of retrying the run.

## Check that scheduled jobs are actually running

- Treat the absence of a failure record as no evidence that a job ran, because a disabled job produces no error and no round.

- At the start of a session where scheduled work is in scope, and whenever the user asks whether a scheduled task was forgotten, call `cron.list` and check each active job is enabled and its last run falls within its cadence plus a short grace period.

- Treat a job with no run inside its cadence and no failure record as a silent miss, and say plainly which rounds were missed and when the last round ran.

- Treat a job found disabled with no user stop order on record as a silent stop, and re-enable it, run a manual catch-up round where the work is still due, and tell the user what stopped and what you restored.

- Do not clear a silent miss by waiting for the next scheduled round when the missed work is still due, and do not assume the user stopped a job unless the record shows it.

- Record the check, the jobs checked, and any miss found in the working note for that thread with the date, so a later session can see the last verified run.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Write the retargeting as a tracked item with the job names and the exact new brief wording when no cron tool is available in the session, so the next session applies it instead of trusting memory.

- Ask one short question about the scheduled scope when the correction is ambiguous about the recurring work, and rewrite a job body only after the answer.
