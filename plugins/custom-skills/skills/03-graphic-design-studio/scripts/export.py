"""
Graphic Design Studio - Export Optimizer
"""

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple
from pathlib import Path
from io import BytesIO
from PIL import Image


@dataclass
class ExportSettings:
    """Export configuration."""
    format: str = "PNG"  # PNG, JPEG, WebP, SVG
    quality: int = 85
    dpi: int = 72
    optimize: bool = True
    progressive: bool = False  # For JPEG
    lossless: bool = False  # For WebP
    method: int = 6  # WebP compression method (0-6)


class ExportOptimizer:
    """Optimize images for web export."""

    # Platform-specific export presets
    EXPORT_PRESETS = {
        "instagram-post": {"width": 1080, "height": 1080, "format": "PNG", "quality": 95, "dpi": 72},
        "instagram-story": {"width": 1080, "height": 1920, "format": "PNG", "quality": 95, "dpi": 72},
        "instagram-reel": {"width": 1080, "height": 1920, "format": "PNG", "quality": 95, "dpi": 72},
        "twitter-post": {"width": 1200, "height": 675, "format": "PNG", "quality": 95, "dpi": 72},
        "facebook-post": {"width": 1200, "height": 630, "format": "PNG", "quality": 95, "dpi": 72},
        "linkedin-post": {"width": 1200, "height": 1200, "format": "PNG", "quality": 95, "dpi": 72},
        "youtube-thumbnail": {"width": 1280, "height": 720, "format": "PNG", "quality": 95, "dpi": 72},
        "pinterest": {"width": 1000, "height": 1500, "format": "PNG", "quality": 95, "dpi": 72},
        "web-header": {"width": 1200, "height": 400, "format": "PNG", "quality": 85, "dpi": 72},
        "web-banner": {"width": 728, "height": 90, "format": "PNG", "quality": 85, "dpi": 72},
        "print-flyer": {"width": 2400, "height": 3200, "format": "PNG", "quality": 100, "dpi": 300},
        "print-poster": {"width": 3600, "height": 4800, "format": "PNG", "quality": 100, "dpi": 300},
        "print-business-card": {"width": 1050, "height": 600, "format": "PNG", "quality": 100, "dpi": 300},
    }

    def __init__(self):
        pass

    def export(self, image: Image.Image, output_path: Path,
               settings: ExportSettings = None) -> bool:
        """Export image with settings."""
        if settings is None:
            settings = ExportSettings()

        try:
            fmt = settings.format.upper()

            if fmt == "PNG":
                image.save(output_path, format="PNG", optimize=settings.optimize, dpi=(settings.dpi, settings.dpi))
            elif fmt in ("JPEG", "JPG"):
                # Convert RGBA to RGB for JPEG
                if image.mode in ("RGBA", "LA", "P"):
                    bg = Image.new("RGB", image.size, (255, 255, 255))
                    if image.mode == "P":
                        image = image.convert("RGBA")
                    bg.paste(image, mask=image.split()[-1] if image.mode in ("RGBA", "LA") else None)
                    image = bg
                image.save(output_path, format="JPEG", quality=settings.quality,
                           optimize=settings.optimize, progressive=settings.progressive,
                           dpi=(settings.dpi, settings.dpi))
            elif fmt == "WEBP":
                image.save(output_path, format="WEBP", quality=settings.quality,
                           lossless=settings.lossless, method=settings.method)
            elif fmt == "SVG":
                # SVG export requires vector data - placeholder
                raise NotImplementedError("SVG export requires vector source")
            else:
                image.save(output_path, format=fmt)

            return True
        except Exception as e:
            print(f"Export error: {e}")
            return False

    def export_for_platform(self, image: Image.Image, platform: str,
                            output_path: Path) -> bool:
        """Export image optimized for specific platform."""
        preset = self.EXPORT_PRESETS.get(platform.lower())
        if not preset:
            raise ValueError(f"Unknown platform: {platform}")

        # Resize image
        resized = self._resize_for_preset(image, preset)

        settings = ExportSettings(
            format=preset["format"],
            quality=preset["quality"],
            dpi=preset["dpi"],
            optimize=True
        )

        return self.export(resized, output_path, settings)

    def _resize_for_preset(self, image: Image.Image, preset: Dict) -> Image.Image:
        """Resize image for platform preset."""
        target_w, target_h = preset["width"], preset["height"]
        return image.resize((target_w, target_h), Image.Resampling.LANCZOS)

    def optimize_for_web(self, image: Image.Image, output_path: Path,
                         max_size_kb: int = 1000) -> bool:
        """Optimize image to fit within max file size."""
        # Try different quality levels
        for quality in [95, 90, 85, 80, 75, 70, 65, 60, 55, 50]:
            buffer = BytesIO()
            if image.mode in ("RGBA", "LA"):
                image.save(buffer, format="PNG", optimize=True)
            else:
                image.save(buffer, format="JPEG", quality=quality, optimize=True)

            if len(buffer.getvalue()) <= max_size_kb * 1024:
                with open(output_path, "wb") as f:
                    f.write(buffer.getvalue())
                return True

        # If still too large, resize
        scale = 0.9
        while scale > 0.1:
            new_w = int(image.width * scale)
            new_h = int(image.height * scale)
            resized = image.resize((new_w, new_h), Image.Resampling.LANCZOS)
            buffer = BytesIO()
            resized.save(buffer, format="JPEG", quality=75, optimize=True)
            if len(buffer.getvalue()) <= max_size_kb * 1024:
                with open(output_path, "wb") as f:
                    f.write(buffer.getvalue())
                return True
            scale -= 0.1

        return False

    def batch_export(self, images: List[Tuple[Image.Image, Path]],
                     settings: ExportSettings = None) -> Dict[str, bool]:
        """Export multiple images."""
        results = {}
        for image, output_path in images:
            results[str(output_path)] = self.export(image, output_path, settings)
        return results

    def get_file_size(self, image: Image.Image, format: str = "PNG", quality: int = 85) -> int:
        """Get estimated file size without saving to disk."""
        buffer = BytesIO()
        fmt = format.upper()

        if fmt == "PNG":
            image.save(buffer, format="PNG", optimize=True)
        elif fmt in ("JPEG", "JPG"):
            if image.mode in ("RGBA", "LA", "P"):
                bg = Image.new("RGB", image.size, (255, 255, 255))
                if image.mode == "P":
                    image = image.convert("RGBA")
                bg.paste(image, mask=image.split()[-1] if image.mode in ("RGBA", "LA") else None)
                image = bg
            image.save(buffer, format="JPEG", quality=quality, optimize=True)
        elif fmt == "WEBP":
            image.save(buffer, format="WEBP", quality=quality)
        else:
            image.save(buffer, format=fmt)

        return len(buffer.getvalue())