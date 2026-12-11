"""
Graphic Design Studio - Palette Tests
"""

import pytest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.palette import ColorPalette, PaletteGenerator


class TestColorPalette:
    """Test ColorPalette dataclass."""

    def test_palette_creation(self):
        """Test palette creation with basic colors."""
        palette = ColorPalette(
            primary="#0066ff",
            secondary="#ffffff",
            accent="#ff6b6b",
            background="#f5f5f5",
            text="#333333"
        )
        assert palette.primary == "#0066ff"
        assert palette.secondary == "#ffffff"
        assert palette.accent == "#ff6b6b"

    def test_shades_generation(self):
        """Test automatic shade generation."""
        palette = ColorPalette(
            primary="#0066ff",
            secondary="#ffffff",
            accent="#ff6b6b",
            background="#f5f5f5",
            text="#333333"
        )
        assert "primary_light" in palette.shades
        assert "primary_dark" in palette.shades
        assert "secondary_light" in palette.shades

    def test_contrast_ratio(self):
        """Test contrast ratio calculation."""
        palette = ColorPalette(
            primary="#0066ff",
            secondary="#ffffff",
            accent="#ff6b6b",
            background="#ffffff",
            text="#000000"
        )
        # Black on white should be 21:1
        ratio = palette.get_contrast_ratio("#000000", "#ffffff")
        assert abs(ratio - 21.0) < 0.1

    def test_accessibility_check(self):
        """Test WCAG accessibility checking."""
        palette = ColorPalette(
            primary="#0066ff",
            secondary="#ffffff",
            accent="#ff6b6b",
            background="#ffffff",
            text="#000000"
        )
        # Black text on white background should pass AA
        assert palette.is_accessible("#000000", "#ffffff", "AA", "normal")
        assert palette.is_accessible("#000000", "#ffffff", "AAA", "normal")

        # Gray text on white might fail AA
        # but we test with a known passing combo
        assert palette.is_accessible(palette.text, palette.background, "AA", "normal")

    def test_to_dict(self):
        """Test palette serialization."""
        palette = ColorPalette(
            primary="#0066ff",
            secondary="#ffffff",
            accent="#ff6b6b",
            background="#f5f5f5",
            text="#333333"
        )
        d = palette.to_dict()
        assert d["primary"] == "#0066ff"
        assert "primary_light" in d

    def test_css_variables(self):
        """Test CSS variable generation."""
        palette = ColorPalette(
            primary="#0066ff",
            secondary="#ffffff",
            accent="#ff6b6b",
            background="#f5f5f5",
            text="#333333"
        )
        css = palette.to_css_variables("--brand")
        assert "--brand-primary: #0066ff;" in css
        assert "--brand-accent: #ff6b6b;" in css


class TestPaletteGenerator:
    """Test PaletteGenerator functionality."""

    def setup_method(self):
        """Set up test fixtures."""
        self.generator = PaletteGenerator()

    def test_generate_complementary(self):
        """Test complementary palette generation."""
        palette = self.generator.generate(
            primary="#0066ff",
            scheme="complementary"
        )
        assert palette.primary == "#0066ff"
        assert palette.secondary != palette.primary
        assert palette.accent != palette.primary

    def test_generate_analogous(self):
        """Test analogous palette generation."""
        palette = self.generator.generate(
            primary="#0066ff",
            scheme="analogous"
        )
        assert palette.primary == "#0066ff"

    def test_generate_triadic(self):
        """Test triadic palette generation."""
        palette = self.generator.generate(
            primary="#0066ff",
            scheme="triadic"
        )
        assert palette.primary == "#0066ff"

    def test_generate_with_custom_secondary(self):
        """Test palette with custom secondary."""
        palette = self.generator.generate(
            primary="#0066ff",
            secondary="#000000",
            scheme="complementary"
        )
        assert palette.secondary == "#000000"

    def test_monochromatic(self):
        """Test monochromatic palette generation."""
        colors = self.generator.generate_monochromatic("#0066ff", steps=5)
        assert len(colors) == 5
        assert colors[0] != colors[-1]

    def test_analogous(self):
        """Test analogous palette generation."""
        colors = self.generator.generate_analogous("#0066ff", count=5)
        assert len(colors) == 5

    def test_hex_rgb_conversion(self):
        """Test hex to RGB conversion."""
        r, g, b = self.generator._hex_to_rgb("#ff0000")
        assert (r, g, b) == (255, 0, 0)

        r, g, b = self.generator._hex_to_rgb("#00ff00")
        assert (r, g, b) == (0, 255, 0)

        r, g, b = self.generator._hex_to_rgb("#0000ff")
        assert (r, g, b) == (0, 0, 255)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])