"""
Graphic Design Studio - Text Layout Engine
"""

from dataclasses import dataclass
from typing import List, Tuple, Optional
from PIL import Image, ImageDraw, ImageFont


@dataclass
class TextStyle:
    """Text styling options."""
    font_path: str = "arial.ttf"
    font_size: int = 32
    color: str = "#000000"
    alignment: str = "left"  # left, center, right, justify
    line_height: float = 1.5
    letter_spacing: int = 0
    max_width: Optional[int] = None
    font_weight: str = "normal"  # normal, bold


@dataclass
class TextBox:
    """Text box with layout."""
    x: int
    y: int
    width: int
    height: int
    lines: List[str]
    total_height: int


class TextLayout:
    """Text layout engine for wrapping and positioning text."""

    def __init__(self):
        pass

    def wrap_text(self, text: str, style: TextStyle,
                  draw: ImageDraw.ImageDraw, font: ImageFont.FreeTypeFont) -> List[str]:
        """Wrap text to fit within max_width."""
        if style.max_width is None:
            return [text]

        words = text.split()
        lines = []
        current_line = []

        for word in words:
            test_line = " ".join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=font)
            width = bbox[2] - bbox[0]

            if width <= style.max_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(" ".join(current_line))
                current_line = [word]

        if current_line:
            lines.append(" ".join(current_line))

        return lines

    def layout_text(self, text: str, style: TextStyle,
                    image_size: Tuple[int, int]) -> TextBox:
        """Layout text within image bounds."""
        # Create temporary image for measurement
        temp_img = Image.new("RGB", (1, 1))
        draw = ImageDraw.Draw(temp_img)

        try:
            font = ImageFont.truetype(style.font_path, style.font_size)
        except:
            font = ImageFont.load_default()

        # Apply letter spacing by adjusting font (simplified)
        # Real implementation would use custom rendering

        # Wrap text
        lines = self.wrap_text(text, style, draw, font)

        # Calculate dimensions
        max_width = style.max_width or 800
        line_heights = []
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font)
            line_heights.append(bbox[3] - bbox[1])

        total_height = int(sum(line_heights) * style.line_height)

        # Position based on alignment
        if style.alignment == "center":
            x = 400  # Centered
        elif style.alignment == "right":
            x = max_width - 50
        else:
            x = 50

        y = 50

        return TextBox(
            x=x,
            y=y,
            width=max_width,
            height=total_height,
            lines=lines,
            total_height=total_height
        )

    def draw_text(self, draw: ImageDraw.ImageDraw, text_box: TextBox,
                  style: TextStyle, font: ImageFont.FreeTypeFont):
        """Draw laid out text onto image."""
        y = text_box.y
        line_spacing = int(style.font_size * (style.line_height - 1))

        for line in text_box.lines:
            if style.alignment == "center":
                bbox = draw.textbbox((0, 0), line, font=font)
                tw = bbox[2] - bbox[0]
                x = text_box.x + (text_box.width - tw) // 2
            elif style.alignment == "right":
                bbox = draw.textbbox((0, 0), line, font=font)
                tw = bbox[2] - bbox[0]
                x = text_box.x + text_box.width - tw
            else:
                x = text_box.x

            draw.text((x, y), line, fill=style.color, font=font)
            y += style.font_size + int(style.font_size * (style.line_height - 1))

    def measure_text(self, text: str, font: ImageFont.FreeTypeFont) -> Tuple[int, int]:
        """Measure text dimensions."""
        temp_img = Image.new("RGB", (1, 1))
        draw = ImageDraw.Draw(temp_img)
        bbox = draw.textbbox((0, 0), text, font=font)
        return bbox[2] - bbox[0], bbox[3] - bbox[1]

    def create_text_image(self, text: str, style: "TextStyle",
                          padding: int = 20) -> "Image.Image":
        """Create an image with just the text."""
        temp_img = Image.new("RGBA", (1, 1))
        draw = ImageDraw.Draw(temp_img)

        try:
            font = ImageFont.truetype(style.font_path, style.font_size)
        except:
            font = ImageFont.load_default()

        lines = self.wrap_text(text, style, draw, font)

        # Calculate size
        max_w = 0
        total_h = 0
        line_height = style.font_size * 1.5

        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font)
            w = bbox[2] - bbox[0]
            h = bbox[3] - bbox[1]
            max_w = max(max_w, w)

        total_h = int(len(lines) * style.font_size * 1.5)

        img = Image.new("RGBA", (max_w + 40, total_h + 40), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        y = 20
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font)
            tw = bbox[2] - bbox[0]
            x = (max_w - tw) // 2
            draw.text((20, y), line, fill="#000000", font=font)
            y += style.font_size * 1.5

        return img