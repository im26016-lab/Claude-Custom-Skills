"""
Graphic Design Studio - Design Studio Tests
"""

import pytest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.design_studio import GraphicDesignStudio, DesignConfig


class TestDesignConfig:
    """Test DesignConfig dataclass."""

    def test_default_config(self):
        """Test default configuration."""
        config = DesignConfig()
        assert config.output_format == "PNG"
        assert config.output_dpi == 72
        assert config.default_width == 1080
        assert config.default_height == 1080
        assert config.brand_primary == "#0066ff"
        assert config.brand_secondary == "#ffffff"
        assert config.brand_accent == "#ff6b6b"
        assert config.font_family == "Inter"
        assert config.font_size_base == 32


class TestGraphicDesignStudio:
    """Test GraphicDesignStudio class."""

    def setup_method(self):
        """Set up test fixtures."""
        self.studio = GraphicDesignStudio()

    def test_initialization(self):
        """Test studio initialization."""
        assert self.studio.config is not None
        assert self.studio.palette_generator is not None
        assert self.studio.template_manager is not None
        assert self.studio.text_layout is not None
        assert self.studio.export_optimizer is not None

    def test_platform_dimensions(self):
        """Test platform dimension retrieval."""
        instagram = self.studio._get_platform_dimensions("instagram")
        assert instagram["width"] == 1080
        assert instagram["height"] == 1080

        twitter = self.studio._get_platform_dimensions("twitter")
        assert twitter["width"] == 1200
        assert twitter["height"] == 675

        linkedin = self.studio._get_platform_dimensions("linkedin")
        assert linkedin["width"] == 1200
        assert linkedin["height"] == 1200

    def test_resize_cover(self):
        """Test image resize with cover mode."""
        from PIL import Image
        img = Image.new("RGB", (2000, 1000), "#ff0000")
        resized = self.studio.resize(img, 500, 500, fit="cover")
        assert resized.size == (500, 500)

    def test_resize_contain(self):
        """Test image resize with contain mode."""
        from PIL import Image
        img = Image.new("RGB", (2000, 1000), "#ff0000")
        resized = self.studio.resize(img, 500, 500, fit="contain")
        # Should fit within 500x500
        assert resized.width <= 500
        assert resized.height <= 500

    def test_apply_filter_blur(self):
        """Test blur filter."""
        from PIL import Image
        img = Image.new("RGB", (100, 100), "#ff0000")
        filtered = self.studio.apply_filter(img, "blur", radius=5)
        assert filtered.size == (100, 100)

    def test_apply_filter_brightness(self):
        """Test brightness filter."""
        from PIL import Image
        img = Image.new("RGB", (100, 100), "#808080")
        filtered = self.studio.apply_filter(img, "brightness", factor=1.5)
        assert filtered.size == (100, 100)

    def test_optimize(self):
        """Test image optimization."""
        from PIL import Image
        img = Image.new("RGB", (100, 100), "#ff0000")
        optimized = self.studio.optimize(img, format="WebP", quality=85)
        assert hasattr(optimized, 'data')
        assert hasattr(optimized, 'format')
        assert hasattr(optimized, 'size_bytes')


if __name__ == "__main__":
    pytest.main([__file__, "-v"])