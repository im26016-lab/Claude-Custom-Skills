"""
Graphic Design Studio - Main Package
"""

__version__ = "1.0.0"
__author__ = "JARVIS"

from .design_studio import GraphicDesignStudio
from .palette import ColorPalette, PaletteGenerator
from .templates import TemplateManager
from .text_layout import TextLayout
from .export import ExportOptimizer

__all__ = [
    "GraphicDesignStudio",
    "ColorPalette",
    "PaletteGenerator",
    "TemplateManager",
    "TextLayout",
    "ExportOptimizer",
]