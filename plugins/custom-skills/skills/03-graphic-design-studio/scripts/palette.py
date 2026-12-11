"""
Graphic Design Studio - Color Palette Generation
"""

from dataclasses import dataclass
from typing import Dict, List, Optional
import colorsys


@dataclass
class ColorPalette:
    """Color palette with accessibility checking."""
    primary: str
    secondary: str
    accent: str
    background: str
    text: str
    success: str = "#27ae60"
    warning: str = "#f39c12"
    error: str = "#e74c3c"
    info: str = "#3498db"

    # Extended palette
    shades: Dict[str, str] = None  # lighter/darker variants

    def __post_init__(self):
        if self.shades is None:
            self.shades = self._generate_shades()

    def _generate_shades(self) -> Dict[str, str]:
        """Generate lighter/darker shades for each main color."""
        shades = {}
        for name, hex_color in [
            ("primary", self.primary),
            ("secondary", self.secondary),
            ("accent", self.accent),
            ("background", self.background),
        ]:
            r, g, b = self._hex_to_rgb(hex_color)
            h, s, l = colorsys.rgb_to_hls(r/255, g/255, b/255)

            shades[f"{name}_light"] = self._rgb_to_hex(*[int(c*255) for c in colorsys.hls_to_rgb(h, min(1.0, l*1.3), s)])
            shades[f"{name}_dark"] = self._rgb_to_hex(*[int(c*255) for c in colorsys.hls_to_rgb(h, max(0.0, l*0.7), s)])
            shades[f"{name}_lighter"] = self._rgb_to_hex(*[int(c*255) for c in colorsys.hls_to_rgb(h, min(1.0, l*1.5), s)])
            shades[f"{name}_darker"] = self._rgb_to_hex(*[int(c*255) for c in colorsys.hls_to_rgb(h, max(0.0, l*0.5), s)])

        return shades

    def _hex_to_rgb(self, hex_color: str) -> tuple:
        hex_color = hex_color.lstrip("#")
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def _rgb_to_hex(self, r: int, g: int, b: int) -> str:
        return f"#{r:02x}{g:02x}{b:02x}"

    def get_contrast_ratio(self, color1: str, color2: str) -> float:
        """Calculate WCAG contrast ratio between two colors."""
        def luminance(hex_color):
            r, g, b = self._hex_to_rgb(hex_color)
            r, g, b = r/255, g/255, b/255
            r = r/12.92 if r <= 0.03928 else ((r+0.055)/1.055)**2.4
            g = g/12.92 if g <= 0.03928 else ((g+0.055)/1.055)**2.4
            b = b/12.92 if b <= 0.03928 else ((b+0.055)/1.055)**2.4
            return 0.2126*r + 0.7152*g + 0.0722*b

        l1 = luminance(color1)
        l2 = luminance(color2)
        lighter = max(l1, l2)
        darker = min(l1, l2)
        return (lighter + 0.05) / (darker + 0.05)

    def is_accessible(self, fg: str = None, bg: str = None, level: str = "AA", size: str = "normal") -> bool:
        """Check if color combination meets WCAG standards."""
        fg = fg or self.text
        bg = bg or self.background

        ratio = self.get_contrast_ratio(fg, bg)

        if level == "AA":
            return ratio >= 4.5 if size == "normal" else ratio >= 3.0
        elif level == "AAA":
            return ratio >= 7.0 if size == "normal" else ratio >= 4.5
        return False

    def to_dict(self) -> Dict[str, str]:
        """Convert palette to dictionary."""
        return {
            "primary": self.primary,
            "secondary": self.secondary,
            "accent": self.accent,
            "background": self.background,
            "text": self.text,
            "success": self.success,
            "warning": self.warning,
            "error": self.error,
            "info": self.info,
            **self.shades
        }

    def to_css_variables(self, *prefixes: str) -> str:
        """Generate CSS custom properties."""
        lines = [":root {"]
        palette = self.to_dict()
        for name, value in palette.items():
            for prefix in prefixes:
                lines.append(f"  {prefix}-{name}: {value};")
        lines.append("}")
        return "\n".join(lines)


class PaletteGenerator:
    """Generate harmonious color palettes."""

    def __init__(self):
        pass

    def generate(self, primary: str, secondary: str = None, accent: str = None,
                 scheme: str = "complementary") -> ColorPalette:
        """Generate color palette based on scheme."""
        primary_rgb = self._hex_to_rgb(primary)
        h, s, l = colorsys.rgb_to_hls(*[c/255 for c in primary_rgb])

        # Generate secondary if not provided
        if secondary is None:
            secondary = self._generate_secondary(h, s, l, scheme)

        # Generate accent if not provided
        if accent is None:
            accent = self._generate_accent(h, s, l, scheme)

        # Generate background and text
        background = self._rgb_to_hex(*[int(c*255) for c in colorsys.hls_to_rgb(h, 0.98, 0.05)])
        text = self._rgb_to_hex(*[int(c*255) for c in colorsys.hls_to_rgb(h, 0.1, s*0.5)])

        return ColorPalette(
            primary=primary,
            secondary=secondary,
            accent=accent,
            background=background,
            text=text
        )

    def _generate_secondary(self, h: float, s: float, l: float, scheme: str) -> str:
        """Generate secondary color based on scheme."""
        if scheme == "complementary":
            new_h = (h + 0.5) % 1.0
        elif scheme == "analogous":
            new_h = (h + 0.083) % 1.0  # 30 degrees
        elif scheme == "triadic":
            new_h = (h + 0.333) % 1.0  # 120 degrees
        elif scheme == "split-complementary":
            new_h = (h + 0.416) % 1.0  # 150 degrees
        elif scheme == "monochromatic":
            new_h = h
        else:
            new_h = (h + 0.5) % 1.0

        return self._rgb_to_hex(*[int(c*255) for c in colorsys.hls_to_rgb(new_h, 0.6, 0.7)])

    def _generate_accent(self, h: float, s: float, l: float, scheme: str) -> str:
        """Generate accent color."""
        if scheme == "complementary":
            new_h = (h + 0.5) % 1.0
        elif scheme == "analogous":
            new_h = (h - 0.083) % 1.0
        elif scheme == "triadic":
            new_h = (h + 0.666) % 1.0
        elif scheme == "split-complementary":
            new_h = (h + 0.583) % 1.0
        elif scheme == "monochromatic":
            new_h = h
        else:
            new_h = (h + 0.5) % 1.0

        return self._rgb_to_hex(*[int(c*255) for c in colorsys.hls_to_rgb(new_h, 0.5, 1.0)])

    def _hex_to_rgb(self, hex_color: str) -> tuple:
        hex_color = hex_color.lstrip("#")
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def _rgb_to_hex(self, r: int, g: int, b: int) -> str:
        return f"#{r:02x}{g:02x}{b:02x}"

    def generate_monochromatic(self, base: str, steps: int = 5) -> List[str]:
        """Generate monochromatic palette."""
        r, g, b = self._hex_to_rgb(base)
        h, s, l = colorsys.rgb_to_hls(r/255, g/255, b/255)

        palette = []
        for i in range(steps):
            new_l = max(0.1, min(0.9, l - 0.2 + i * 0.4 / (steps - 1)))
            palette.append(self._rgb_to_hex(*[int(c*255) for c in colorsys.hls_to_rgb(h, s, new_l)]))
        return palette

    def generate_analogous(self, base: str, count: int = 5) -> List[str]:
        """Generate analogous palette."""
        r, g, b = self._hex_to_rgb(base)
        h, s, l = colorsys.rgb_to_hls(r/255, g/255, b/255)

        palette = []
        step = 0.05  # ~18 degrees
        for i in range(count):
            new_h = (h - step * (count // 2) + i * step) % 1.0
            palette.append(self._rgb_to_hex(*[int(c*255) for c in colorsys.hls_to_rgb(new_h, s, l)]))
        return palette