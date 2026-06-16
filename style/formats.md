# Formats

| Format | Intent | Generation size | Downstream target |
|---|---|---:|---:|
| `reels` | Reels, Shorts, vertical VK clips | `1024x1536` | `1080x1920` crop/upscale if needed |
| `horizontal` | VK/Telegram/Zen horizontal post | `1536x864` | `1920x1080` upscale if needed |
| `square` | Square post | `1024x1024` | `1080x1080` upscale if needed |
| `youtube` | YouTube thumbnail | `1536x864` | `1920x1080` upscale if needed |
| `telegram` | Telegram card | `1200x640` | `1200x630` crop |
| `zen-cover` | Dzen cover | `1200x672` | `1200x675` crop/upscale |

Note: `gpt-image-2` accepts arbitrary resolutions when width and height are divisible by 16 and the aspect ratio is within supported limits. Some publishing targets, such as 1200x630 or 1200x675, are not divisible by 16, so generate the nearest safe size and crop downstream.
