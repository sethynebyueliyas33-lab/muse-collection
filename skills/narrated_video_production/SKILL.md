# Narrated Video Production

## Storyboard and build the video

- Start from a shot list that names each shot's picture, duration, narration line and subtitle, and keep the timing and copy in one data file so one edit re-times the whole video.

- Render the video from code (for example a Remotion React project) so every frame is reproducible, and use only self-drawn graphics and system fonts with no paid or external assets.

- Check each shot as a rendered still before the full render, fixing layout problems such as title line breaks early.

- For audio-only work use [Podcast Production](/opt/muse/skills/generate_podcast/SKILL.md) instead, which covers composed episodes, voices and publishing.

## Synthesize voiceover and music

- Synthesize the narration per shot with a neural TTS voice (a local engine such as Piper keeps it free and offline), and fit each segment to its shot window by adjusting the speech rate so every segment ends before its shot does.

- Verify each segment's duration against its window and leave a short pause at every shot change.

- Compose the background music from scratch (chord pads, arpeggio and bass work well), give it a fade in at the start and a fade out at the end, and duck it under the voiceover so it never competes with the narration.

- Mix voice and music to one timeline that matches the video's total duration exactly, then check the mix peaks and average loudness before muxing.

## Verify sound and file compatibility

- Mux with `ffmpeg` to 48 kHz AAC stereo and put the playback index at the front of the file (`-movflags +faststart`) so streaming and mobile players find the audio track.

- Probe the finished file with `ffprobe`: confirm an audio stream exists, check its level at several timestamps across the whole duration, and confirm the total duration matches the video.

- When playback is silent, diagnose in this order: first prove the file carries sound with `ffprobe`, then suspect the player. Preview players in chat apps commonly autoplay muted, which no re-export will fix.

- Never re-export for a suspected file defect before the `ffprobe` check has ruled the file in or out.

## Deliver for direct playback

- Deliver the video so the user can press play and hear it immediately: a preview page with a large download button, or the video file sent directly.

- On iPhone do not route the user through a multi-step Files app save flow. If the user rejects a delivery path once, replace it with a direct previewable download instead of explaining the rejected steps again.

- State the link expiry when the link is temporary, and confirm which version is the final one when several exist. For lasting storage or shared links use [File Hosting](/opt/muse/skills/file-hosting/SKILL.md).

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer the narration script and subtitles as separate files so the user can review the copy or remix the audio.

- Use licensed or royalty-free music when the user prefers a produced track over a synthesized one.

- Offer a voice, pacing or language variant only after the user has heard the first version, and re-synthesize just the changed shots.
