from __future__ import annotations

from pathlib import Path


SUPPORTED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
MAX_IMAGE_BYTES = 50 * 1024 * 1024

FORMAT_SIZES = {
    "reels": "1024x1536",
    "reels_cover": "1024x1536",
    "horizontal": "1536x864",
    "horizontal_post": "1536x864",
    "square": "1024x1024",
    "square_post": "1024x1024",
    "youtube": "1536x864",
    "youtube_thumbnail": "1536x864",
    "telegram": "1200x640",
    "telegram_landscape": "1200x640",
    "instagram_feed_portrait": "1088x1360",
    "instagram_landscape": "1200x640",
    "dzen_cover": "1200x672",
    "vk_post": "1536x864",
    "universal_social_preview": "1536x864",
}


def parse_bool(value: str) -> bool:
    normalized = value.strip().lower()
    if normalized in {"true", "1", "yes", "y", "да"}:
        return True
    if normalized in {"false", "0", "no", "n", "нет"}:
        return False
    raise ValueError(f"Expected true|false for boolean argument, got: {value}")


def list_reference_images(directory: Path) -> list[Path]:
    if not directory.exists():
        return []
    return sorted(
        path
        for path in directory.iterdir()
        if path.is_file() and path.suffix.lower() in SUPPORTED_IMAGE_EXTENSIONS
    )


def parse_screenshot_paths(raw: str) -> list[Path]:
    if not raw:
        return []
    return [Path(part.strip()) for part in raw.split(",") if part.strip()]


def validate_image_file(path: Path) -> Path:
    resolved = path.expanduser().resolve()
    if not resolved.exists():
        raise FileNotFoundError(f"Image input not found: {path}")
    if not resolved.is_file():
        raise ValueError(f"Image input is not a file: {path}")
    if resolved.suffix.lower() not in SUPPORTED_IMAGE_EXTENSIONS:
        raise ValueError(f"Unsupported image extension for {path}; use png, jpg, jpeg, or webp")
    if resolved.stat().st_size > MAX_IMAGE_BYTES:
        raise ValueError(f"Image is larger than 50MB: {path}")
    return resolved


def validate_screenshots(paths: list[Path]) -> list[Path]:
    return [validate_image_file(path) for path in paths]


def validate_sam_references(skill_root: Path) -> list[Path]:
    sam_dir = skill_root / "references" / "sam_sharipov"
    refs = list_reference_images(sam_dir)
    if not refs:
        raise FileNotFoundError(
            "Requested --with-sam true, but references/sam_sharipov/ has no png/jpg/webp images. "
            "No fallback person will be generated."
        )
    return [validate_image_file(path) for path in refs]


def size_for_format(cover_format: str) -> str:
    try:
        return FORMAT_SIZES[cover_format]
    except KeyError as exc:
        allowed = "|".join(FORMAT_SIZES)
        raise ValueError(f"Unsupported --format {cover_format!r}; expected {allowed}") from exc
