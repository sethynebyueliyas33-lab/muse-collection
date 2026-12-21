# X Auto-Reply Pre-Send Check

## Grep the batch before you send it

- Save the full batch of draft replies to one text file before you send any reply in that batch.

- Run grep over that file for each banned ending and opening in the list below, and read the grep output line by line.

- Treat 是行, 是吧, 是真, 是多 and 是开 as banned endings.

- Treat 哈哈 followed by a comma, 是啊 followed by a comma, and 对 followed by a comma as banned openings, and treat a bare 嗯 as a banned whole reply.

- Treat a reply that starts with 先 plus a verb as banned, and treat a reply that starts with a number as banned.

- Treat a reply that ends with 就是 plus a noun, or 才是 plus a noun, as banned.

- Read the current banned list in ~/workspace/goals/x-2/hidden_files/voice-study.md at the start of each round, and add any new banned string the user set since the last round to your grep list.

- Write the grep result in the round note, and never write that the batch has no banned phrase unless the grep output shows zero matches.

## Check shape and duplicates in the batch

- Allow two or three replies in a batch of five to share one sentence shape, and allow a batch to use only two shapes in total.

- Check that the shape distribution of this batch differs from the previous batch, and rewrite the batch when it matches the previous batch distribution.

- Cap shape 3, restating the other poster's frame, at one reply per batch.

- Compare each draft with the replies already sent that night, and rewrite any draft that repeats an exact text sent earlier that night.

- Check that at least one reply in each batch carries doubt or confusion when the posts allow it, and change a batch of five pure approvals to likes only where no doubt fits.

- Do not use a fixed rotation of shapes across batches, and let the shape follow the feeling of each post instead of a set order.

## Rewrite or drop, never send on a claim

- Rewrite any reply that grep flags, and run grep again over the rewritten batch before you send it.

- Drop a reply to a like only when you cannot rewrite it without a banned phrase or without breaking the shape limits above.

- Send nothing from a batch until the final grep shows zero matches and the duplicate check is done.

- When a later count finds a banned phrase in a sent reply, stop the round and add that exact phrase to the grep list before the next batch.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for a fresh manual reply example when a new post type keeps failing the grep check, and use that example to replace the banned shape.

- Use a like only for posts you do not understand, instead of forcing a reply that fits a banned shape.
