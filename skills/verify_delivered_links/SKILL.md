# Verify delivered links

## Verify the exact link before you deliver it

- Open the exact link with `browser.open` before you hand it to the user, and deliver only the form you actually opened.

- Use only a link the user gave, a link saved from earlier work, or a link returned by `browser.search`, and never construct a URL or a scheme from memory.

- Treat a page that is a robot check, a sign-in wall, an error page, or a different item from the one you meant as unverified, and do not deliver it as the target.

- Name what you opened and what it showed when you deliver the link, so the user can see the check behind it.

## Treat app deep links as untested until proven

- Treat a web link that opens in the browser as proof for the web page only, because it does not prove an app scheme opens to the same item in the app.

- Offer at most one untested deep link candidate at a time, label it untested in plain words, and say exactly what you could not check.

- Stop after one failed deep link attempt and diagnose the failure before you offer another form, instead of guessing the next scheme variant.

- Make the verified web link the primary delivery when the deep link is untested, so the user always has one working route to the item.

## Say what you verified and record it

- Say plainly when a link cannot be verified from the cloud, and ask the user to test the single candidate on their device and report what happened.

- Record the verified link form in the working note for that thread with the date, so the next delivery starts from the verified form instead of a new guess.

- Hold a link you cannot verify and cannot label clearly instead of delivering it with a claim that it works.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Give the verified web link plus the app name and the exact item title to search inside the app, so the user can reach the item even when the deep link is untested.

- Ask the user to test one candidate on their device and report the result before you offer another form.
