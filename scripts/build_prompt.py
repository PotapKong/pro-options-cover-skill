from __future__ import annotations

from dataclasses import dataclass


BRAND_DEFAULT = "ПРО ОПЦИОНЫ"


FORMAT_NOTES = {
    "reels": "Vertical 9:16 cover, keep critical text in central safe zone, never below 78% height.",
    "reels_cover": "Vertical 9:16 cover, keep critical text in central safe zone, never below 78% height.",
    "horizontal": "Horizontal 16:9 post, main headline in upper third.",
    "horizontal_post": "Horizontal 16:9 post, main headline in upper third.",
    "square": "Square 1:1 post, strong centered or upper-half headline.",
    "square_post": "Square 1:1 post, strong centered or upper-half headline.",
    "youtube": "YouTube thumbnail, huge mobile-readable headline, avoid bottom-right critical text.",
    "youtube_thumbnail": "YouTube thumbnail, huge mobile-readable headline, avoid bottom-right critical text.",
    "telegram": "Telegram card generated at 1200x640 for downstream crop to 1200x630.",
    "telegram_landscape": "Telegram card generated at 1200x640 for downstream crop to 1200x630.",
    "instagram_feed_portrait": "Instagram feed portrait 4:5, keep title in the central 70% of the canvas.",
    "instagram_landscape": "Instagram landscape preview, very large text and center-weighted composition.",
    "dzen_cover": "Dzen 16:9 cover, keep critical content inside central 4:3 safe-zone.",
    "vk_post": "VK post/preview, keep critical text away from all four edges.",
    "universal_social_preview": "Universal 16:9 social preview, robust center-weighted composition.",
}


@dataclass(frozen=True)
class PromptRequest:
    cover_format: str
    title: str
    subtitle: str = ""
    brand: str = BRAND_DEFAULT
    with_sam: bool = False
    screenshot_count: int = 0


def build_prompt(request: PromptRequest) -> str:
    """Build one strict prompt for gpt-image-2."""
    format_note = FORMAT_NOTES[request.cover_format]
    subtitle_line = f'Subtitle: "{request.subtitle}".' if request.subtitle else "No subtitle unless composition needs a tiny support line."
    sam_line = (
        "Use the supplied Sam Sharipov reference images as identity source; preserve face, age, head shape, proportions, hair, expression, and recognizable features. Do not invent a different person."
        if request.with_sam
        else "No expert portrait unless supplied or explicitly requested."
    )
    screenshots_line = (
        f"Use the {request.screenshot_count} supplied real screenshots as actual video/interview cards. Do not alter faces or rewrite embedded screenshot text."
        if request.screenshot_count
        else "Do not create fake screenshots or video previews."
    )

    return f"""Create a professional cover for the Russian options-trading media project "{request.brand}".

Format: {request.cover_format}. {format_note}
Main title, exact text: "{request.title}".
{subtitle_line}
Brand plate: small "{request.brand}", thin deep-green outline, white or deep-green text, never larger than the main title.

Visual style:
- Dark premium trading/media poster, realistic and sharp.
- Background: real trading terminal, monitors with candlestick charts, trader workstation, exchange studio, or moody Moscow Exchange atmosphere.
- Typography: huge bold condensed sans-serif feel, like Bebas Neue / Oswald / Anton / Druk-like / DIN Condensed-like.
- Text must be readable as a thumbnail.
- Palette: background #070A0D / #0B1014 / #111820, deep exchange green #00B86B or #00C853, support green #16D17A, white #F4F6F7, gray #AAB3B8.
- Use red #D63A32 only for rare risk accents.
- Highlight at most one key word in deep green.

Reference rules:
- {sam_line}
- {screenshots_line}

Composition rules:
- Maximum 2-3 text blocks.
- Keep safe zones for the selected format.
- Make the result look like a real Telegram/Reels/YouTube cover, not AI concept art.

Strict negatives:
- No acid lime, no #C6FF00, no #D4FF00, no neon-lime wash.
- No small paragraphs, lists, long video descriptions, disclaimers, or tiny labels.
- No crypto-casino aesthetic, no "легкие деньги", no "гарантированный заработок", no "секретная схема".
- No plastic 3D, no random chess pieces, shields, coins, fantasy risk symbols, fake logos, watermarks, pseudo-brands.
- No fake screenshots, no face changes on screenshots, no rewritten screenshot text.
"""
