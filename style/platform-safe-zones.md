# Platform Safe Zones

Use this file together with `safe-zones.md`. The rule is simple: keep all critical text, faces, brand marks, and meaningful symbols away from edges and away from platform UI overlays.

## Instagram / Reels Safe-Zone

- Use vertical 9:16 composition.
- Keep the main title in the central visual zone.
- Keep side margins at least 6% of canvas width.
- Do not place key text in the bottom 15-20% of the cover.
- Do not place the main title below 78% of canvas height.
- Avoid critical text near the very top, where profile/header UI can compete with the image.
- For feed portrait (`instagram_feed_portrait`), keep the title in the central 70% of the canvas and avoid tight top/bottom placement.

## Telegram Mobile Readability

- Assume the image is often viewed as a small mobile card.
- Use one large headline and at most one short subtitle.
- Avoid text smaller than a visible subtitle; no paragraphs or multi-line fine print.
- Keep the headline in the left/central area with enough dark background behind it.
- Do not rely on tiny screenshot text to carry meaning.
- For `telegram_landscape`, keep important content inside the central 80% width and 75% height.

## YouTube Thumbnail Readability

- Prioritize one huge title phrase, readable on a phone.
- Keep faces, if present, large and cleanly separated from the headline.
- Do not put key text in the bottom-right area where runtime badges and UI can appear.
- Avoid thin type, low-contrast gray text, and multi-line explanations.
- Use deep green as one strong accent, not as a full glow over the whole frame.

## Dzen 16:9 With Central 4:3 Safe-Zone

- Compose the full image as 16:9, but keep critical title, faces, screenshots, and brand plate inside a central 4:3 safe-zone.
- Treat the left and right outer edges as crop-risk areas.
- Keep the headline near the upper or central third, not pressed to the edges.
- If using screenshots, keep each card fully visible inside the central safe-zone unless the crop is intentional and non-critical.

## VK Variants

- For `vk_post`, choose horizontal 16:9 for feed posts and vertical 9:16 for clips.
- VK previews may crop differently across feed, mobile, desktop, and clip surfaces.
- Keep critical text away from all four edges.
- For vertical VK clips, follow the Reels bottom-safe rule: no key text in the bottom 15-20%.
- For horizontal VK posts, keep the main title in the upper third and centered away from left/right crop risk.

## Universal Edge Rules

- No critical text near edges.
- No logo, face, or key symbol should touch the crop boundary.
- Leave at least 6% side margin on vertical covers and at least 5% margin on horizontal covers.
- Do not place key text in the bottom 15-20% for vertical covers.
- Background details may extend to edges; meaning-bearing content should not.
- If unsure about the final platform, use `universal_social_preview` with a center-weighted 16:9 composition.
