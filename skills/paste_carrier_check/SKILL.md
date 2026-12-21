# Copy-ready paste carrier check

## Confirm the paste surface and length before you build

- Ask which surface the user will paste into and which device the user will use.

- Treat a surface difference as a different test, because a carrier that works in a computer browser may fail in an app preview.

- Treat length as part of the carrier decision, because short posts and long articles use different carriers under the current user rule.

- Separate a content change from a carrier change, because changing illustrations to real screenshots changes the pictures and leaves the carrier unchanged.

- Record the surface, the length, the image form and the carrier in the delivery note so a later rebuild starts from that record.

## Use the confirmed mapping for short posts and long articles

- Deliver short posts as plain body text by default so the user can read them directly without horizontal scrolling.

- Use a copyable code block for a short post only when the user explicitly asks to paste it out.

- Treat recitation, quotation and content to read directly as plain body text even when the content is short.

- Do not deliver short posts as Word files or any other file.

- Do not attach the original article link or any source link in a derivative post when the user shares a transcription of someone else content.

- Keep source links in dedup or notes files for later checks instead of the chat body.

- Keep only the official or order link at the end where the format calls for it and no transcription exception applies.

- Deliver GitHub student-pack long articles as Word plus an image pack, and keep that exception in the delivery note.

- Treat base64 inline images as dropped by the X editor when the user pastes from a computer browser for image-bearing long articles.

- Treat Word as the carrier that carries real image data and survives pasting into X from a computer browser for those long articles.

- Avoid base64 inline images as the only carrier for image-bearing long articles on a computer browser.

- Avoid expiring online image links as the only carrier when the paste may happen after expiry.

- Treat a user order for a different carrier as a signal to record the failure that prompted the order and to update the confirmed mapping, rather than as a reason to restart carrier trials from the beginning.

## Deliver once and lock the confirmed carrier

- Deliver the primary carrier and the fallback together so the user does not need a second delivery to get a working carrier.

- Name the fallback plainly and say when to use it.

- Diagnose the surface and the length first when a paste fails and change the carrier once with that diagnosis recorded.

- Keep Word for later long articles on the same surface after a paste succeeds on X from a computer browser.

- Update scheduled work to the new carrier at the same time as a delivery that confirms it.

- Change the carrier only when the surface or the length changes or a new paste failure proves the current carrier fails on that surface.

- Do not reintroduce base64 inline images for image-bearing long articles on a computer browser after they failed on that surface.

## Verify the artifact before you claim delivery

- For a short post in plain body text check that the complete body is present and readable before delivery.

- For a short post in a code block check that the code block holds the complete body and that the intro line sits above it before delivery.

- Check that no original article link or source link is attached in a derivative post from a shared transcription.

- Open the delivered file from its local path and confirm it opens before you describe it as delivered.

- Check each image as bytes in the delivered file instead of trusting a link or a build log.

- Open the Word file and count the images inside it before you claim the images are embedded.

- Deliver the image or file itself as a local previewable download instead of sending only a link to it where file delivery applies.

- State that no image is attached when the source post has no image instead of substituting a generated image.

- Use only real screenshots when the user asks for real screenshots and never present a generated diagram as a real screenshot.

- Remove captions, annotations, arrows and watermarks from a screenshot when the user asks for a clean screenshot and check the cleaned file again before delivery.

- Hold a defective sample and fix it instead of delivering it with a claim that it is verified.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep the editable source beside the carrier so a text change does not force a new carrier choice.

- Keep images in a numbered pack as a manual fallback when the editor drops embedded images.
