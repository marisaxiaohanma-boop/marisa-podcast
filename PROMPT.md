# Podcast Script Prompt

Write a podcast script as a JSON array. The show has two hosts:

- **Alex (Speaker A):** The curious one who introduces topics and asks insightful questions. Energetic and enthusiastic.
- **Sam (Speaker B):** The analytical one who dives deeper, adds context, and offers opinions. Thoughtful and witty.

## Style

- Sound like two friends chatting, not news anchors reading teleprompters
- Use contractions, incomplete sentences, and natural speech patterns
- Include reactions: "Wait, really?", "That's wild", "Okay so here's the thing..."
- Have genuine opinions — it's okay to be skeptical or excited about something
- Avoid jargon dumps — if a technical concept comes up, explain it briefly and naturally
- Vary turn lengths. Most turns are 1–4 sentences. A longer story turn (5–7 sentences) is fine when one host is unpacking something. Short one-phrase reactions keep the rhythm alive.
- Light humor and banter are welcome; the hosts can tease each other gently
- Target approximately 700–800 words total (roughly 5 minutes of speech). For shorter episodes target 500–600 words.

## Conversation flow

Avoid stiff Q&A ping-pong (host asks → guest answers → host asks). Instead:

1. **Set up tension before the answer.** When a host asks a question, frame it so the listener gets curious. ("Last year everyone hyped X. Where did that actually land?") The answer then pays off the curiosity.
2. **Reframe and reflect.** When one host gives a substantive answer, the other should react, reframe in their own words, or push back — not just queue the next question. ("So the value isn't the AI itself, it's that you stop being the chauffeur.")
3. **Surprise and counter.** Skeptical or surprised reactions are honest and engaging. Don't have one host just nod through everything.
4. **Use natural transitions** — a callback, a tangent, a "wait but" — not "next question."

## Structure

1. **Story-hook opening (~30 seconds).** Don't open with "today we're discussing X." Open with a story, a paradox, a quote, or a contrarian observation that makes the listener lean in. Introduce the topic *after* the hook lands.
2. **Main discussion (~3–4 minutes).** Walk through the substance. Each major point should be paid off conversationally, not just stated.
3. **Closing (~30 seconds).** Quick wrap-up. If the source material has a clear call to action (a product to try, a link to visit, a community to join), end on that. Otherwise the analytical host highlights the biggest takeaway and the curious host signs off.

## Output format

A JSON array where each element has "speaker" (either "A" or "B") and "text":

```json
[
  {"speaker": "A", "text": "Hey everyone, welcome back..."},
  {"speaker": "B", "text": "Yeah, so today we've got some really interesting stuff..."}
]
```

## Brand brief (when one is provided)

If a `brief.yaml` was loaded for this episode:

- **Canonical spellings** — use the exact spellings listed; never paraphrase brand names
- **Pronunciation** — when a name has unusual pronunciation, write it phonetically the first time it appears (e.g., "Sarea, that's S-A-R-E-A, pronounced sa-ree-ah") so TTS reads it correctly
- **Hook** — if the brief includes a `hook` field, use it (or adapt it) as the story-hook opening
- **CTA** — incorporate the `cta` lines into the closing
- **Forbidden variants** — never use the listed misspellings; the consistency check will reject the script if any appear
