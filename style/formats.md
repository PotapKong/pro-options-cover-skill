# Formats

Use these canonical format keys in prompts, filenames, and handoffs. Legacy aliases such as `reels`, `youtube`, `horizontal`, `telegram`, and `square` may be accepted by scripts, but agent-facing briefs should prefer the keys below.

| Format key | Platform / use | Aspect | Generation size | Downstream target | Notes |
|---|---|---:|---:|---:|---|
| `reels_cover` | Instagram Reels, Shorts, VK clips | 9:16 | `1024x1536` | `1080x1920` | Keep key text central; no critical text in bottom 15-20%. |
| `youtube_thumbnail` | YouTube thumbnail | 16:9 | `1536x864` | `1920x1080` | Huge headline, strong face/text contrast, readable on mobile. |
| `horizontal_post` | Generic horizontal post | 16:9 | `1536x864` | `1920x1080` | Main title in upper third; good for VK, Telegram, Dzen cross-posting. |
| `telegram_landscape` | Telegram card/link preview image | approx 1.91:1 | `1200x640` | `1200x630` crop | Generate 1200x640, then crop to 1200x630 if required. |
| `square_post` | Square social post | 1:1 | `1024x1024` | `1080x1080` | Strong centered or upper-half headline; avoid edge-heavy composition. |
| `instagram_feed_portrait` | Instagram feed portrait | 4:5 | `1088x1360` | `1080x1350` crop | Best non-Reels feed format; keep title away from top/bottom UI zones. |
| `instagram_landscape` | Instagram feed landscape | 1.91:1 | `1200x640` | `1080x566` or `1200x628` crop | Needs very large text; landscape feed thumbnails get visually compressed. |
| `dzen_cover` | Dzen article/video cover | 16:9 | `1200x672` | `1200x675` crop/upscale | Keep important content inside central 4:3 safe-zone. |
| `vk_post` | VK feed post / clip preview | flexible | `1536x864` or `1024x1536` | platform crop | Choose horizontal for posts, vertical for clips; avoid text near all edges. |
| `universal_social_preview` | Cross-platform fallback preview | 16:9 | `1536x864` | `1200x675` / `1920x1080` | Use when destination is unclear; robust center-weighted composition. |

## API Size Rule

`gpt-image-2` accepts arbitrary resolutions when width and height are divisible by 16 and the aspect ratio is within supported limits. Some publishing targets, such as 1200x630, 1080x1350, or 1200x675, are not divisible by 16, so generate the nearest safe size and crop downstream.
