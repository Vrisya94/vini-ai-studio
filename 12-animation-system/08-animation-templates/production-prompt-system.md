# Production Prompt System
ID: VINI-MOT-TPL-PROMPT-001 | v1.0

## Prompt-to-brief workflow
A person or compatible language model interprets a prompt, selects one of the eight template IDs, checks actual master index names and IDs, and writes a JSON brief conforming to animation-brief-schema.json. Generator accepts structured JSON only. If topic is outside the library, report missing assets and request review; never invent an ID. Ask for clarification if the topic cannot be represented. Do not fetch external assets or personal recordings. The brief is not a render request.

## Reusable prompt
"Create a draft educational animation plan for Kaysan, ages 4–6. Topic: [topic]. Language: [id-ID/en-US/bilingual]. Duration: [integer seconds]. Template: [registered template ID]. Output profile: [lite/standard/full_hd]. Use original verified Visual Asset IDs from the selected collections. Output one JSON brief with project_id, template_id, topic, audience_age, language, duration_seconds, output_profile and items. For Storybook/Presentation include text and/or text_en according to language. For quiz use illustrations without embedded labels. No invented Audio IDs, no actual audio, no rendering or cloud activation. Check scene duration before generating."

## Examples (exact tested briefs in example-animation-briefs.json)
| Template | Prompt intent |
|---|---|
| Alphabet | Letter A and B, bilingual, 16 seconds |
| Number | Numbers 1–5, bilingual, 60 seconds |
| Vocabulary | Apple and cat bilingual labels, 16 seconds |
| Color & Shape | Red and circle, bilingual, 16 seconds |
| Storybook | Kaysan opens a book and sees an apple illustration, ID, 20 seconds; authored text required |
| Quiz | Name cat and dog from unlabeled pictures, ID, 32 seconds |
| Presentation | Book and pencil uses, ID, 20 seconds; authored explanation required |
| Short | Apple vocabulary, bilingual, 12 seconds, landscape |

No new project may be represented as a tested video. Review topic, text, exact concept, audio and rights before actual production.
