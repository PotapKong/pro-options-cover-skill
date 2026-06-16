---
name: pro-options-cover-skill
description: Generate premium branded covers for the Russian media project "Про опционы" across Reels, Telegram, VK, Dzen, YouTube, and posts. Use when Codex, OpenClaw, Hermes, or another agent needs a dark trading/media poster in the project style, especially with Sam Sharipov references, real episode screenshots, options trading topics, risk-management covers, thumbnails, or social media artwork. Image generation must use only OpenAI gpt-image-2 and must fail explicitly if that model is unavailable.
---

# Pro Options Cover Skill

Use this skill to generate covers for "Про опционы" in a consistent premium trading/media style. The output must look like a professional social/video cover, not crypto-casino hype and not generic AI concept art.

## Hard Model Rule

Generate images only through OpenAI `gpt-image-2`.

- Do not use Midjourney, SDXL, Flux, DALL-E 3, Ideogram, Leonardo, Dreamina, or any other model.
- Do not silently substitute another OpenAI image model.
- If `gpt-image-2` is unavailable, return an explicit error and stop.
- If image inputs are present, use the OpenAI image edit path with `model="gpt-image-2"`.

## Workflow

1. Accept the user's request and extract the title, subtitle, format, topic, required people, and any input images.
2. Determine the format: `reels`, `horizontal`, `square`, `youtube`, or `telegram`.
3. Determine whether the cover needs expert Sam Sharipov.
4. If Sam is needed, check `references/sam_sharipov/` for real reference photos.
5. If episode/interview/video screenshots are needed, check `references/screenshots/` or use explicit screenshot paths from the user.
6. Build the prompt using `style/*.md` and the matching template in `prompts/*.md`.
7. Generate the image only through `gpt-image-2`.
8. Review the result with the checklist below.
9. Save the PNG in `output/`.
10. Return the file path and a short description of what was generated.

## Prompt Assembly

Load only the files needed for the task:

- Always read `style/visual-style.md`, `style/prompt-rules.md`, `style/negative-rules.md`, `style/safe-zones.md`, `style/platform-safe-zones.md`, and `style/formats.md`.
- Read one format prompt from `prompts/`.
- For "Что посмотреть? Интервью с трейдерами", read `prompts/interview-selection.md`.
- For risk-management topics, also read `prompts/risk-options.md`.

Keep text to 2-3 blocks maximum:

- Main title: large, bold condensed sans-serif feel.
- Subtitle: optional, short, clearly below title.
- Brand plate: small "ПРО ОПЦИОНЫ", never bigger than the title.

## Reference Handling

### Sam Sharipov

When the user asks for Sam:

- Use real image inputs from `references/sam_sharipov/`.
- Preserve recognizable face, age, head shape, proportions, hair, facial features, and expression.
- Do not invent Sam without references.
- Do not turn him into a generic "AI expert" or younger actor.
- You may change background, lighting, clothing, and composition if the cover needs it.

### Screenshots

When the user asks for episodes, interviews, "what to watch", or video cards:

- Use only real screenshots from `references/screenshots/` or explicit user-provided paths.
- Do not generate fake UI previews.
- Do not rewrite text visible inside screenshots.
- Do not alter faces on screenshots.
- You may place screenshots in cards, add a subtle frame, dark overlay, play icon, or concise label.

## Script Usage

Use the bundled script for deterministic generation:

```bash
python scripts/generate_image.py --format reels --title "Как контролировать риск в опционах?" --subtitle "Без паники и плеча" --output output/risk-reels.png
```

With Sam:

```bash
python scripts/generate_image.py --format youtube --title "Опционы без иллюзий" --subtitle "Сэм Шарипов" --with-sam true --output output/sam-youtube.png
```

With four real screenshots:

```bash
python scripts/generate_image.py --format horizontal --title "ЧТО ПОСМОТРЕТЬ?" --subtitle "Интервью с трейдерами" --screenshots "references/screenshots/ep1.png,references/screenshots/ep2.png,references/screenshots/ep3.png,references/screenshots/ep4.png" --output output/interviews.png
```

## Quality Checklist

Before returning the result, verify:

- Main text is large and readable as a thumbnail.
- No small descriptive overload.
- Green is deep trading green, not acid lime.
- Background is realistic: terminal, trader desk, charts, exchange studio, or Moscow Exchange mood.
- The expert's face is preserved when Sam references are used.
- Screenshots are real and not rewritten.
- Reels safe zones are respected; no critical text below 78% height.
- Horizontal title sits in the upper third.
- Brand plate is small and organic.
- No random chess pieces, shields, coins, fantasy risk symbols, fake logos, watermarks, or pseudo-brands.
- No promises such as "гарантированный заработок", "легкие деньги", or "секретная схема".

## If Generation Fails

Return a concise failure message with:

- The exact reason.
- Confirmation that no fallback model was used.
- Which references or arguments need to be fixed, if applicable.
