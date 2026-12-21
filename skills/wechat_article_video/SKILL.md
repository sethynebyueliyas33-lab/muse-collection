# Download video from WeChat articles

## Get the full signed URL

- Open the WeChat article page and find the embedded video URL on mpvideo.qpic.cn.

- Copy the complete signed URL with every parameter, including dis_k, dis_t, play_scene, auth_info and auth_key.

- Never trim the URL down to dis_k alone, because that form returns 403.

- Re-extract the URL from a fresh page load when a saved one stops working, since the signature expires.

## Download with the page identity

- Download over https with the article URL as the referer, a WeChat user agent and the page cookies.

- Run the download with `muse.exec` and keep the full signed URL intact in the request.

- Choose the highest tier the page offers, up to 1080P H.264, and step down only when a tier is missing.

## Verify before you deliver

- Verify the downloaded file by actual playback and a frame check against the original, not by a format list.

- Confirm the video plays end to end and matches the article video before you deliver or post it.

- Report the tier you downloaded and what remains unverified when a check cannot be completed.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [WeChat article pages](https://mp.weixin.qq.com/) for the article text and the embedded video. Carry the article URL into `browser.browse`, extract the full signed video URL from the page, and verify the downloaded file against the page video.

## Alternatives for better results

- Re-extract the signed URL from a fresh page load when a download returns 403, instead of retrying the same expired link.

- Transcribe the article text only when the page carries no embedded video, and say so in the delivery.

- Never substitute a video from another source without naming the substitution to the user first.
