# Video Production and Delivery

## Choose the route and define the cut

- Identify the route before you build. Use the clean mix route for a pure film music mix, the narrated route for a short explainer, and the Jianying route only when the user asks for a Jianying draft or rebuild.

- Tell a story a stranger can follow without background knowledge. Keep completeness first, then beat matching, subtitles, sound effects, rhythm, clarity, and color.

- For a clean version, hold the definition for the whole mix. Use the confirmed audio in full, keep no narration, no burned lyrics, and no opening or closing titles, and use dissolve transitions.

- Treat clean as zero source watermark at the highest available clarity. Follow an explicit clean brief over default branding, and add the user watermark only when the brief calls for it.

- For a narrated video, start from a shot list that names each shot picture, duration, narration line, and subtitle. Keep timing and copy in one data file so one edit re-times the whole video.

- Render reproducible video from code when that route fits, and check each shot as a rendered still before the full render. Fix layout problems such as title line breaks before the full render.

## Source and clean every segment

- Take the highest clarity source available, and state plainly which clarity the finished cut actually reaches.

- Verify the source is the film or material it claims to be before you cut. Check title, frames, and dialogue instead of trusting the file name.

- For a clean film mix, use complete original film uploads for source segments. Never use a trailer, a commentary cut, or finished work by another creator as a clean source.

- Inspect every segment for watermarks before you cut, including scrolling text, like popups, stickers, glows, and faint watermarks.

- Clean a segment only when removal leaves no visible trace. Treat frame by frame inpainting as untested until a cleaned segment passes the frame check.

- Swap a segment for a clean window or a clean source when you cannot remove its watermark without a trace. Never deliver residual watermark animation with a disclosure in a clean version.

- Say so before you cut when no watermark-free complete original exists. Do not start a clean delivery on watermarked segments alone.

## Build voice, music, and Jianying drafts

- Use a real human voice clone for narration by default. Do not use mechanical built-in text to speech or a synthetic stock voice unless the user explicitly chooses that voice for this task.

- Generate or import narration one sentence or one shot at a time. Verify each segment exists, is audible at the start and end, fits its window, and leaves a short pause at the shot change.

- Rework unclear cloned speech instead of shipping it. Keep the voice age, gender, and delivery style matched to the brief, and check names and tone-sensitive words by listening.

- Compose or license background music so it never competes with narration. Fade it in and out, duck it under voice, match the total duration exactly, and check peaks and average loudness before muxing.

- In a Jianying web rebuild, confirm the draft count and the materials box separately before you rebuild. A deleted draft does not remove its materials.

- Never empty Jianying trash to free cloud space unless the user explicitly asks for that step. Emptying trash can destroy the draft timeline, panels, and voice segments beyond recovery.

- Route Jianying cloud deletion to the user phone app when the web editor shows no delete entry or capacity display. Keep a local copy of the script and original footage list before any cloud cleanup.

- Keep Jianying voice fragments near the playhead until every sentence has voice. Mute original sound on narration segments after voice work is complete, then place panels and labels.

- Export a Jianying version only through Jianying native export as a local MP4 that previews directly. Never present an equivalent pipeline file as a Jianying version.

## Verify sound, frames, and delivery

- Mux final video as H.264 video with AAC audio and put the playback index at the front with `-movflags +faststart`. Keep the file directly previewable on the user phone.

- Probe the finished file with `ffprobe` before delivery. Confirm an audio stream exists, check level at several timestamps, and confirm total duration matches the intended cut.

- When playback is silent, prove whether the file carries sound with `ffprobe` before you re-export. Preview players commonly autoplay muted, and no re-export fixes that player behavior.

- Re-check a clean version at 2 frames per second before delivery. Hold the cut and fix failing segments when any checked frame shows a source watermark.

- Check duration against the confirmed audio, transitions, subtitle timing, and final version identity in the same verification pass.

- Deliver the finished file directly or through a preview page with a large download button. Do not route the user through a multi-step Files app save flow.

- State the checked clarity, sound check result, frame check result when relevant, and which version is final. Label any untested route or unverified segment plainly instead of claiming success.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Report uncleanable segments and clean alternatives before you spend a full cut when the full timeline cannot be made clean.

- Keep cleaned segments and numbered narration sentences beside the timeline so a re-cut does not force re-cleaning or lose sentence order.

- Offer the narration script and subtitles as separate files when the user may review copy or remix audio.

- Use licensed or royalty-free music when the user prefers a produced track over composed music.
