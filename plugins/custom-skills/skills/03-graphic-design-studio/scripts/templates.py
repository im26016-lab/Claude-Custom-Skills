"""
Graphic Design Studio - Template Manager
"""

from pathlib import Path
from typing import Dict, List, Optional, Any
import json


class TemplateManager:
    """Manage design templates."""

    def __init__(self, templates_path: Path):
        self.templates_path = Path(templates_path)
        self._ensure_default_templates()

    def _ensure_default_templates(self):
        """Create default templates if they don't exist."""
        self.templates_path.mkdir(parents=True, exist_ok=True)

        for subdir in ["brand", "social", "marketing", "elements"]:
            (self.templates_path / subdir).mkdir(exist_ok=True)

        self._create_brand_templates()
        self._create_social_templates()
        self._create_marketing_templates()
        self._create_element_templates()

    def _create_brand_templates(self):
        """Create brand templates."""
        templates = {
            "color-palette.json": {
                "name": "Brand Color Palette",
                "category": "brand",
                "fields": {
                    "primary": {"type": "color", "label": "Primary Color", "default": "#0066ff"},
                    "secondary": {"type": "color", "label": "Secondary Color", "default": "#ffffff"},
                    "accent": {"type": "color", "label": "Accent Color", "default": "#ff6b6b"},
                    "scheme": {"type": "select", "label": "Harmony Scheme",
                              "options": ["complementary", "analogous", "triadic", "split-complementary", "monochromatic"],
                              "default": "complementary"}
                }
            },
            "typography.json": {
                "name": "Typography System",
                "category": "brand",
                "fields": {
                    "font_family": {"type": "font", "label": "Font Family", "default": "Inter"},
                    "heading_size": {"type": "number", "label": "Heading Size", "default": 48},
                    "body_size": {"type": "number", "label": "Body Size", "default": 16},
                    "line_height": {"type": "number", "label": "Line Height", "default": 1.5}
                }
            },
            "brand-guidelines.json": {
                "name": "Brand Guidelines",
                "category": "brand",
                "fields": {
                    "logo_usage": {"type": "textarea", "label": "Logo Usage Rules"},
                    "color_usage": {"type": "textarea", "label": "Color Usage Rules"},
                    "typography_rules": {"type": "textarea", "label": "Typography Rules"},
                    "imagery_style": {"type": "textarea", "label": "Imagery Style"}
                }
            }
        }

        for filename, content in templates.items():
            filepath = self.templates_path / "brand" / filename
            if not filepath.exists():
                with open(filepath, "w") as f:
                    json.dump(content, f, indent=2)

    def _create_social_templates(self):
        """Create social media templates."""
        templates = {
            "instagram-post.json": {
                "name": "Instagram Post",
                "category": "social",
                "platform": "instagram",
                "dimensions": {"width": 1080, "height": 1080},
                "fields": {
                    "text": {"type": "textarea", "label": "Post Text"},
                    "background": {"type": "color", "label": "Background Color", "default": "#0a0a0f"},
                    "brand_color": {"type": "color", "label": "Brand Color", "default": "#0066ff"},
                    "accent_color": {"type": "color", "label": "Accent Color", "default": "#ff6b6b"}
                }
            },
            "instagram-story.json": {
                "name": "Instagram Story",
                "category": "social",
                "platform": "instagram-story",
                "dimensions": {"width": 1080, "height": 1920},
                "fields": {
                    "text": {"type": "textarea", "label": "Story Text"},
                    "background": {"type": "color", "label": "Background Color", "default": "#1e1e1e"},
                    "brand_color": {"type": "color", "label": "Brand Color", "default": "#00d4ff"}
                }
            },
            "twitter-post.json": {
                "name": "Twitter Post",
                "category": "social",
                "platform": "twitter",
                "dimensions": {"width": 1200, "height": 675},
                "fields": {
                    "text": {"type": "textarea", "label": "Tweet Text"},
                    "background": {"type": "color", "label": "Background Color", "default": "#ffffff"},
                    "brand_color": {"type": "color", "label": "Brand Color", "default": "#000000"}
                }
            },
            "linkedin-post.json": {
                "name": "LinkedIn Post",
                "category": "social",
                "platform": "linkedin",
                "dimensions": {"width": 1200, "height": 1200},
                "fields": {
                    "text": {"type": "textarea", "label": "Post Text"},
                    "background": {"type": "color", "label": "Background Color", "default": "#f5f5f5"},
                    "brand_color": {"type": "color", "label": "Brand Color", "default": "#0066ff"}
                }
            }
        }

        for filename, content in templates.items():
            filepath = self.templates_path / "social" / filename
            if not filepath.exists():
                with open(filepath, "w") as f:
                    json.dump(content, f, indent=2)

    def _create_marketing_templates(self):
        """Create marketing templates."""
        templates = {
            "flyer.json": {
                "name": "Marketing Flyer",
                "category": "marketing",
                "dimensions": {"width": 1200, "height": 1600},
                "fields": {
                    "title": {"type": "text", "label": "Title"},
                    "subtitle": {"type": "text", "label": "Subtitle"},
                    "body": {"type": "textarea", "label": "Body Text"},
                    "background": {"type": "color", "label": "Background", "default": "#ffffff"},
                    "brand_color": {"type": "color", "label": "Brand Color", "default": "#0066ff"}
                }
            },
            "poster.json": {
                "name": "Poster",
                "category": "marketing",
                "dimensions": {"width": 1800, "height": 2400},
                "fields": {
                    "headline": {"type": "text", "label": "Headline"},
                    "subheadline": {"type": "text", "label": "Sub-headline"},
                    "details": {"type": "textarea", "label": "Details"},
                    "cta": {"type": "text", "label": "Call to Action"},
                    "background": {"type": "color", "label": "Background", "default": "#ffffff"},
                    "brand_color": {"type": "color", "label": "Brand Color", "default": "#0066ff"}
                }
            },
            "business-card.json": {
                "name": "Business Card",
                "category": "marketing",
                "dimensions": {"width": 1050, "height": 600},  # 3.5" x 2" at 300 DPI
                "fields": {
                    "name": {"type": "text", "label": "Name"},
                    "title": {"type": "text", "label": "Title"},
                    "company": {"type": "text", "label": "Company"},
                    "email": {"type": "text", "label": "Email"},
                    "phone": {"type": "text", "label": "Phone"},
                    "website": {"type": "text", "label": "Website"},
                    "background": {"type": "color", "label": "Background", "default": "#ffffff"},
                    "brand_color": {"type": "color", "label": "Brand Color", "default": "#0066ff"}
                }
            }
        }

        for filename, content in templates.items():
            filepath = self.templates_path / "marketing" / filename
            if not filepath.exists():
                with open(filepath, "w") as f:
                    json.dump(content, f, indent=2)

    def _create_element_templates(self):
        """Create element templates."""
        templates = {
            "logo-position.json": {
                "name": "Logo Position",
                "category": "elements",
                "fields": {
                    "position": {"type": "select", "label": "Position",
                                "options": ["top-left", "top-right", "bottom-left", "bottom-right", "center"],
                                "default": "top-left"},
                    "margin": {"type": "number", "label": "Margin (px)", "default": 20},
                    "size": {"type": "number", "label": "Size (%)", "default": 15}
                }
            },
            "text-layout.json": {
                "name": "Text Layout",
                "category": "elements",
                "fields": {
                    "alignment": {"type": "select", "label": "Alignment",
                                 "options": ["left", "center", "right", "justify"],
                                 "default": "center"},
                    "line_height": {"type": "number", "label": "Line Height", "default": 1.5},
                    "letter_spacing": {"type": "number", "label": "Letter Spacing", "default": 0},
                    "max_width": {"type": "number", "label": "Max Width (%)", "default": 80}
                }
            },
            "grid-system.json": {
                "name": "Grid System",
                "category": "elements",
                "fields": {
                    "columns": {"type": "number", "label": "Columns", "default": 12},
                    "gutter": {"type": "number", "label": "Gutter (px)", "default": 24},
                    "margin": {"type": "number", "label": "Margin (px)", "default": 48}
                }
            }
        }

        for filename, content in templates.items():
            filepath = self.templates_path / "elements" / filename
            if not filepath.exists():
                with open(filepath, "w") as f:
                    json.dump(content, f, indent=2)

    def list_templates(self) -> List[Dict[str, Any]]:
        """List all available templates."""
        templates = []
        for category_dir in self.templates_path.iterdir():
            if category_dir.is_dir():
                for template_file in category_dir.glob("*.json"):
                    try:
                        with open(template_file) as f:
                            data = json.load(f)
                        templates.append({
                            "id": template_file.stem,
                            "name": data.get("name", template_file.stem),
                            "category": data.get("category", category_dir.name),
                            "platform": data.get("platform"),
                            "dimensions": data.get("dimensions"),
                            "fields": list(data.get("fields", {}).keys())
                        })
                    except Exception:
                        continue
        return templates

    def get_template(self, template_id: str) -> Optional[Dict[str, Any]]:
        """Get a template by ID."""
        for category_dir in self.templates_path.iterdir():
            if category_dir.is_dir():
                template_file = category_dir / f"{template_id}.json"
                if template_file.exists():
                    try:
                        with open(template_file) as f:
                            return json.load(f)
                    except Exception:
                        return None
        return None

    def save_template(self, template_id: str, category: str, data: Dict[str, Any]) -> bool:
        """Save a custom template."""
        category_dir = self.templates_path / category
        category_dir.mkdir(exist_ok=True)
        template_file = category_dir / f"{template_id}.json"
        try:
            with open(template_file, "w") as f:
                json.dump(data, f, indent=2)
            return True
        except Exception:
            return False