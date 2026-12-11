"""
Graphic Design Studio - Main Design Studio Class
"""

from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass
import json

from .palette import ColorPalette, PaletteGenerator
from .templates import TemplateManager
from .text_layout import TextLayout
from .export import ExportOptimizer


@dataclass
class DesignConfig:
    """Design configuration."""
    output_format: str = "PNG"
    output_dpi: int = 72
    default_width: int = 1080
    default_height: int = 1080
    padding: int = 20
    brand_primary: str = "#0066ff"
    brand_secondary: str = "#ffffff"
    brand_accent: str = "#ff6b6b"
    font_family: str = "Inter"
    font_size_base: int = 32


class GraphicDesignStudio:
    """Main graphic design studio for creating visual content."""

    def __init__(self, config_path: Optional[str] = None):
        self.config = DesignConfig()
        self.base_path = Path(__file__).parent.parent

        if config_path and Path(config_path).exists():
            with open(config_path) as f:
                config_data = json.load(f)
                for key, value in config_data.items():
                    if hasattr(self.config, key):
                        setattr(self.config, key, value)

        self.palette_generator = PaletteGenerator()
        self.template_manager = TemplateManager(self.base_path / "templates")
        self.text_layout = TextLayout()
        self.export_optimizer = ExportOptimizer()

    def create_palette(self, primary: str = None, secondary: str = None,
                       accent: str = None, scheme: str = "complementary") -> ColorPalette:
        """Create a brand color palette."""
        primary = primary or self.config.brand_primary
        secondary = secondary or self.config.brand_secondary
        accent = accent or self.config.brand_accent

        return self.palette_generator.generate(
            primary=primary,
            secondary=secondary,
            accent=accent,
            scheme=scheme
        )

    def create_social_post(self, platform: str, text: str,
                           background: str = None,
                           brand_color: str = None,
                           accent_color: str = None,
                           output_path: str = None) -> Path:
        """Create social media post for platform."""
        from PIL import Image, ImageDraw, ImageFont

        # Get platform dimensions
        dimensions = self._get_platform_dimensions(platform)
        width, height = dimensions["width"], dimensions["height"]

        # Create image
        bg_color = background or self.config.brand_secondary
        img = Image.new("RGB", (width, height), bg_color)
        draw = ImageDraw.Draw(img)

        # Add text
        brand_c = brand_color or self.config.brand_primary
        accent_c = accent_color or self.config.brand_accent

        # Try to load font
        try:
            font = ImageFont.truetype("arial.ttf", 48)
        except:
            font = ImageFont.load_default()

        # Draw text centered
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) // 2
        y = (height - text_height) // 2

        draw.text((x, y), text, fill=brand_c, font=font)

        # Save
        if output_path:
            out = Path(output_path)
        else:
            out = Path(f"social_post_{platform}.png")
        img.save(out)
        return out

    def create_logo(self, text: str, style: str = "minimalist",
                    output_path: str = None, size: Tuple[int, int] = (512, 512)) -> Path:
        """Create logo from text."""
        from PIL import Image, ImageDraw, ImageFont

        img = Image.new("RGBA", size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Style-based design
        if style == "minimalist":
            # Simple text
            try:
                font = ImageFont.truetype("arial.ttf", min(size) // 4)
            except:
                font = ImageFont.load_default()

            bbox = draw.textbbox((0, 0), text, font=font)
            tw = bbox[2] - bbox[0]
            th = bbox[3] - bbox[1]
            x = (size[0] - tw) // 2
            y = (size[1] - th) // 2
            draw.text((x, y), text, fill="#000000", font=font)

        elif style == "bold":
            # Bold with background
            try:
                font = ImageFont.truetype("arialbd.ttf", min(size) // 3)
            except:
                font = ImageFont.load_default()

            bbox = draw.textbbox((0, 0), text, font=font)
            tw = bbox[2] - bbox[0]
            th = bbox[3] - bbox[1]
            x = (size[0] - tw) // 2
            y = (size[1] - th) // 2

            # Background circle
            padding = 20
            draw.ellipse([x-padding, y-padding, x+tw+padding, y+th+padding], fill="#0066ff")
            draw.text((x, y), text, fill="#ffffff", font=font)

        elif style == "monogram":
            # First letters only
            initials = "".join([w[0] for w in text.split() if w]).upper()[:2]
            try:
                font = ImageFont.truetype("arialbd.ttf", min(size) // 2)
            except:
                font = ImageFont.load_default()

            bbox = draw.textbbox((0, 0), initials, font=font)
            tw = bbox[2] - bbox[0]
            th = bbox[3] - bbox[1]
            x = (size[0] - tw) // 2
            y = (size[1] - th) // 2
            draw.text((x, y), initials, fill="#0066ff", font=font)

        # Save
        if output_path:
            out = Path(output_path)
        else:
            out = Path(f"logo_{style}.png")
        img.save(out)
        return out

    def create_flyer(self, title: str, subtitle: str = "", body: str = "",
                     background: str = None, brand_color: str = None,
                     output_path: str = None) -> Path:
        """Create marketing flyer."""
        from PIL import Image, ImageDraw, ImageFont

        width, height = 1200, 1600  # A5-ish
        bg_color = background or "#ffffff"
        img = Image.new("RGB", (width, height), bg_color)
        draw = ImageDraw.Draw(img)

        brand_c = brand_color or self.config.brand_primary

        try:
            title_font = ImageFont.truetype("arialbd.ttf", 64)
            sub_font = ImageFont.truetype("arial.ttf", 32)
            body_font = ImageFont.truetype("arial.ttf", 24)
        except:
            title_font = sub_font = body_font = ImageFont.load_default()

        y = 80
        # Title
        bbox = draw.textbbox((0, 0), title, font=title_font)
        tw = bbox[2] - bbox[0]
        draw.text(((width - tw) // 2, y), title, fill=brand_c, font=title_font)
        y += bbox[3] - bbox[1] + 20

        # Subtitle
        if subtitle:
            bbox = draw.textbbox((0, 0), subtitle, font=sub_font)
            tw = bbox[2] - bbox[0]
            draw.text(((width - tw) // 2, y), subtitle, fill="#666666", font=sub_font)
            y += bbox[3] - bbox[1] + 30

        # Body
        if body:
            # Simple word wrap
            words = body.split()
            line = ""
            for word in words:
                test = line + " " + word if line else word
                bbox = draw.textbbox((0, 0), test, font=body_font)
                if bbox[2] - bbox[0] > width - 100:
                    bbox = draw.textbbox((0, 0), line, font=body_font)
                    tw = bbox[2] - bbox[0]
                    draw.text(((width - tw) // 2, y), line, fill="#333333", font=body_font)
                    y += bbox[3] - bbox[1] + 10
                    line = word
                else:
                    line = test
            if line:
                bbox = draw.textbbox((0, 0), line, font=body_font)
                tw = bbox[2] - bbox[0]
                draw.text(((width - tw) // 2, y), line, fill="#333333", font=body_font)

        # Save
        if output_path:
            out = Path(output_path)
        else:
            out = Path("flyer.png")
        img.save(out)
        return out

    def _get_platform_dimensions(self, platform: str) -> Dict[str, int]:
        """Get dimensions for social platform."""
        dimensions = {
            "instagram": {"width": 1080, "height": 1080},
            "instagram-story": {"width": 1080, "height": 1920},
            "instagram-reel": {"width": 1080, "height": 1920},
            "twitter": {"width": 1200, "height": 675},
            "facebook": {"width": 1200, "height": 630},
            "linkedin": {"width": 1200, "height": 1200},
            "youtube-thumbnail": {"width": 1280, "height": 720},
            "pinterest": {"width": 1000, "height": 1500},
        }
        return dimensions.get(platform.lower(), {"width": 1080, "height": 1080})

    def load_image(self, path: str):
        """Load image for editing."""
        from PIL import Image
        return Image.open(path)

    def resize(self, image, width: int, height: int, fit: str = "cover"):
        """Resize image."""
        from PIL import Image
        if fit == "cover":
            return image.resize((width, height), Image.Resampling.LANCZOS)
        elif fit == "contain":
            img = image.copy()
            img.thumbnail((width, height), Image.Resampling.LANCZOS)
            # Pad to exact size
            new_img = Image.new("RGB", (width, height), (255, 255, 255))
            new_img.paste(img, ((width - img.width) // 2, (height - img.height) // 2))
            return new_img
        return image.resize((width, height), Image.Resampling.LANCZOS)

    def apply_filter(self, image, filter_type: str, **kwargs):
        """Apply filter to image."""
        from PIL import ImageFilter, ImageEnhance

        if filter_type == "blur":
            radius = kwargs.get("radius", 2)
            return image.filter(ImageFilter.GaussianBlur(radius))
        elif filter_type == "sharpen":
            return image.filter(ImageFilter.SHARPEN)
        elif filter_type == "edge-detect":
            return image.filter(ImageFilter.FIND_EDGES)
        elif filter_type == "brightness":
            factor = kwargs.get("factor", 1.0)
            return ImageEnhance.Brightness(image).enhance(factor)
        elif filter_type == "contrast":
            factor = kwargs.get("factor", 1.0)
            return ImageEnhance.Contrast(image).enhance(factor)
        elif filter_type == "color":
            factor = kwargs.get("factor", 1.0)
            return ImageEnhance.Color(image).enhance(factor)
        return image

    def optimize(self, image, format: str = "WebP", quality: int = 85):
        """Optimize image for web."""
        from io import BytesIO
        import os

        buffer = BytesIO()
        if format.upper() == "JPEG":
            image.save(buffer, format="JPEG", quality=quality, optimize=True)
        elif format.upper() == "PNG":
            image.save(buffer, format="PNG", optimize=True)
        elif format.upper() == "WEBP":
            image.save(buffer, format="WEBP", quality=quality, method=6)
        else:
            image.save(buffer, format=format)

        class OptimizedImage:
            def __init__(self, data, fmt):
                self.data = data
                self.format = fmt
                self.size_bytes = len(data)

            def save(self, path):
                with open(path, "wb") as f:
                    f.write(self.data)

        return OptimizedImage(buffer.getvalue(), format)