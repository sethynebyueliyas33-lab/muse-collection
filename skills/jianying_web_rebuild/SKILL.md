# Jianying Web Rebuild

## Generate voice one sentence at a time

- Generate each narration sentence as a single text to speech item instead of sending a long script as one batch.

- Add text, paste one sentence, select the voice chosen for the draft, and check the sync voice and text box for that sentence before generation.

- Wait for the applying prompt to appear and then disappear twice before you treat that sentence as complete.

- Verify the new voice fragment exists before you start the next sentence.

- Abandon batch generation after one stall instead of retrying it repeatedly, and restart the remaining sentences one at a time.

## Protect drafts and materials

- Confirm the draft count and the materials box separately before you rebuild, because a deleted draft does not remove its materials.

- Never empty the trash to free cloud space unless the user explicitly asks for that step, because emptying the trash destroys the draft timeline and its panels and voice segments beyond recovery.

- Route cloud deletion to the user phone app, because the web editor shows no delete entry and no capacity display on its homepage.

- Keep a local copy of the script and the original footage list before any cloud cleanup, so a rebuild can start from local inputs.

## Finish only through a native export

- Leave voice fragments stacked near the playhead until every sentence has voice, and do not drag sort fragments in the middle of generation.

- Mute the original sound on narration segments after all voice generation is complete, and place panels and labels only after the voice track is complete.

- Export only through the Jianying native export as a local MP4 file that can be previewed directly.

- Never present an equivalent pipeline file as a Jianying version, and report no delivery when no native export exists.

- Treat post-voice sorting and the native export as the completion checklist for the next rebuild, and report what actually completed instead of claiming success in advance.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to clear cloud space in the phone app before a rebuild starts, so the web session is not blocked midway.

- Check each voice fragment for audibility at the start and at the end of the draft before export, rather than judging the draft from its total duration alone.

- Keep the script in numbered sentences outside the editor, so a failed batch or a lost draft does not lose the sentence order.
