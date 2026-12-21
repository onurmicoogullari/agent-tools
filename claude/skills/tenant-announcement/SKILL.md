---
name: tenant-announcement
description: Use when drafting a message to tenants or the container community channel about a platform change, rollout, maintenance or disruption. Produces a short Swedish message with English technical terms.
---

# Tenant announcement

Write in Swedish and keep technical terms in English. Address the teams as "ni".

## Before writing

- Check the facts: what changes, in which environment, when, and who is affected. Never guess about disruption; say what was checked.
- Mention only what tenants see. Leave out internal component names, PRs and stories.
- Link to docs with `https://app-platform.skane.se/<page>`.

## Format

Plain text in a code block, ready to paste. Headings on their own line, one to three sentences under each.

The title says what changes and in which environment, in at most 10 words and without a period, such as "PriorityClass nekas på tenant workloads i Test".

```text
<Titel>

Hej!

<När> <vad som händer> i <miljö>.

Vad ändras?
<Ändringen, vad den gäller och var ni ser den.>

Förväntad påverkan
<Störningar eller inga, vad som händer med det som redan kör, och vad vi har kontrollerat.>

Behöver ni göra något?
<Konkret åtgärd och vad som händer annars, eller "Nej".>

Vad blir effekten?
<Nettoeffekten för er när ändringen är på plats.>

<Vart ni vänder er med frågor eller undantag.>
```

After the block, tell the user when to send it and what to fill in. Never send it yourself.
