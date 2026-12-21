# Verify delegated delivery

## Check the artifact on disk

- Ask the worker for the exact path, byte size, and duration for every claimed file.

- Open each claimed path yourself and confirm the bytes are present and the content matches the claim.

- Treat a file that is missing, zero bytes, truncated, or unplayable as not delivered.

## Verify log and draft claims

- Search the worker own log for the exact sentence it quotes before you accept that a prior round left work for this round.

- Check a draft against the pushed list before you deliver it, and remove any item already pushed.

- Retrieve a single source claim before you include it, and exclude it when no retrieval supports it.

- Check every date and time in a draft against the source timestamp, and correct the draft when they disagree.

- Treat a log sentence you cannot find and a claim with no retrieval as unverified, and do not relay any of them as fact.

## Report only what you verified

- Do not relay a worker claim in your own words as a fact.

- Label anything you could not check as unverified in plain words.

## Available connectors

- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.

## Alternatives for better results

- Ask the worker to quote the log line and the source for each factual claim.
