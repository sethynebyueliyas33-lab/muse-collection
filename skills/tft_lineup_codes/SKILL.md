# TFT Lineup Code Recommendation

## Check the season and the field

- Read the latest user message and the current TFT section in memory before you recommend any code.

- Use only codes for the current season version the user names, and drop every code from a previous season.

- Treat a season update as a hard break, and do not reuse a code from before the update.

- Ask which field the user wants only when the latest message does not already say, and use that field for every recommendation in the reply.

- Read the current excluded card list in memory before you choose cards, and treat the latest user correction as the current list.

## Check the energy cap and the exclusion list

- Sum the energy of the three time cards before you send any set.

- Compare the sum with the cap for the chosen field, stable 8, volatile 10 and unknown 15, and drop the set when the sum goes over the cap.

- Check all three card names against the full excluded card list in memory, and drop the set when any card is on the list.

- State the summed energy in the reply so the user can see the check.

## Build the recommendation in the required form

- Give each recommendation as one code plus its three matching time cards plus a simple operation line plus a field label.

- Never send a code alone, and never send a recommendation without its three time cards.

- Label the field as stable, volatile or unknown in every recommendation.

- Use only time cards the user has, and drop any set that needs an excluded card.

- Give only codes, and never add manual steps for building the lineup by hand.

- Recommend directly, and do not ask for screenshots or a card inventory first.

## Keep time cards and pieces apart

- List only real time card names in the three card slots, and never put a piece name in a time card slot.

- Check each card name against the current season before you send it, and drop the set when a card no longer exists or no longer works.

- State the operation line in simple terms the user can follow during a game, and keep it short.

## Label what is verified and what is not

- Mark each code as verified imported only when the user or a real import confirmed it, and mark every other code as unverified.

- Never claim a code works when you have not seen it imported, and never invent or reformat a code to make it work.

- Drop a code at once when the user says it is invalid, and never send that code again in a later reply.

- Keep verified, dead and unverified codes apart in your notes, and check that list before you recommend.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a fresh set for the same field when the user says a set is boring, nerfed or too much effort, and keep the required form for the replacement.

- Update the excluded card list in memory when the user says they drew a new card, and use the updated list for the next recommendation.
