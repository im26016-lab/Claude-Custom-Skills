---
name: "graphic-design-studio"
description: "Professional graphic design studio for creating brand assets, social media graphics, illustrations, and visual content with programmatic control and reusable templates."
version: "1.0.0"
author: "JARVIS"
license: "MIT"
category: "design"
tags: ["design", "graphics", "PIL", "cairosvg", "brand", "social-media", "assets", "visual-content"]
---

# Graphic Design Studio

## Overview

A programmatic graphic design studio for creating professional brand assets, social media graphics, illustrations, and various visual content. Supports programmatic generation with PIL/Pillow, SVG manipulation with Cairo, color theory, layout management, and export to multiple formats.

## Capabilities

- **Brand Asset Creation**: Logos, color palettes, typography systems, brand guidelines
- **Social Media Graphics**: Posts for Instagram, Facebook, Twitter, LinkedIn, TikTok
- **Marketing Materials**: Flyers, brochures, posters, business cards
- **Image Editing**: Resize, crop, rotate, filter, color adjustment, background removal
- **Template System**: Reusable templates for consistent branding
- **Color Theory**: Color palette generation, harmonies, contrast checking
- **Typography**: Font pairing, text layout, hierarchy management
- **Export Optimization**: PNG, JPEG, SVG, WebP with platform-specific settings

## Installation

```bash
# 1. Copy to skills directory
cp -r graphic-design-studio ~/.claude/skills/

# 2. Install Python dependencies
pip install -r graphic-design-studio/requirements.txt --break-system-packages

# 3. Verify installation
python graphic-design-studio/scripts/verify_install.py

# 4. Test with demo
python graphic-design-studio/scripts/create_demo.py --output ~/design_sample.png
```

## Quick Start

### Create a Brand Color Palette
```bash
design create-palette \
  --primary "#0066ff" \
  --secondary "#ffffff" \
  --accent "#ff6b6b" \
  --output palette.json
```

### Design Social Media Post
```bash
design create-post \
  --platform instagram \
  --text "Check out our new product!" \
  --background "#0a0a0f" \
  --brand-color "#0066ff" \
  --output post.png
```

### Generate Logo Variation
```bash
design create-logo \
  --text "BRAND" \
  --style "minimalist" \
  --output logo.png
```

### Create Marketing Flyer
```bash
design create-flyer \
  --title "Product Launch" \
  --subtitle "December 15, 2024" \
  --body "Join us for an exciting announcement..." \
  --background "#ffffff" \
  --brand-color "#0066ff" \
  --output flyer.png
```

## CLI Commands

```
design create-palette      Create brand color palette
design create-post         Create social media graphic
design create-logo         Generate logo from text
design create-flyer        Create marketing flyer
design resize              Resize image for platform
design add-text            Add text to existing image
design filter              Apply filter to image
design optimize            Optimize image for web
design template            List/manage templates
```

## Configuration

### config.yaml
```yaml
# Design defaults
defaults:
  output_format: "PNG"
  output_dpi: 72
  width: 1080
  height: 1080
  padding: 20

# Brand configuration
brand:
  primary_color: "#0066ff"
  secondary_color: "#ffffff"
  accent_color: "#ff6b6b"
  font_family: "Inter"
  font_size_base: 32

# Export presets
export_presets:
  instagram-post:
    width: 1080
    height: 1080
    format: "PNG"
    dpi: 72
    quality: 95

  instagram-story:
    width: 1080
    height: 1920
    format: "PNG"
    dpi: 72
    quality: 95

  twitter-post:
    width: 1200
    height: 675
    format: "PNG"
    dpi: 72
    quality: 95

  facebook-post:
    width: 1200
    height: 630
    format: "PNG"
    dpi: 72
    quality: 95

  linkedin-post:
    width: 1200
    height: 1200
    format: "PNG"
    dpi: 72
    quality: 95

  web-header:
    width: 1200
    height: 400
    format: "PNG"
    dpi: 72
    quality: 85

  web-banner:
    width: 728
    height: 90
    format: "PNG"
    dpi: 72
    quality: 85

# Color palette generation
palette_generation:
  scheme: "complementary"  # complementary, analogous, triadic, split-complementary, monochromatic
  contrast_ratio: 4.5      # WCAG AA minimum for normal text

# Font configuration
fonts:
  default: "Inter"
  google_fonts: true
  google_font_names: ["Inter", "Roboto", "Open Sans", "Montserrat", "Poppins"]

# Template directory
templates:
  path: "./templates"
  auto_load: true
```

## Python API

```python
from graphic_design import GraphicDesign, ColorPalette, TemplateManager

# Initialize design studio
gd = GraphicDesign(config_path="config.yaml")

# Create a color palette
palette = gd.create_palette(
    primary="#0066ff",
    secondary="#ffffff",
    accent="#ff6b6b",
    scheme="complementary"
)

# Create social media post
gd.create_social_post(
    platform="instagram",
    text="Check out our new product!",
    background="#0a0a0f",
    brand_color="#0066ff",
    output_path="post.png"
)

# Create logo
gd.create_logo(
    text="BRAND",
    style="minimalist",
    output_path="logo.png"
)

# Create flyer
gd.create_flyer(
    title="Product Launch",
    subtitle="December 15, 2024",
    body="Join us for an exciting announcement...",
    background="#ffffff",
    brand_color="#0066ff",
    output_path="flyer.png"
)

# Load and edit existing image
image = gd.load_image("existing.png")
resized = gd.resize(image, width=1080, height=1080)
filtered = gd.apply_filter(image, "blur", radius=5)
optimized = gd.optimize(image, format="WebP", quality=85)
```

## Color Palette Generation

```python
from graphic_design import GraphicDesign

gd = GraphicDesign()

# Generate harmonious palettes
palette = gd.generate_palette(
    base_color="#0066ff",
    scheme="analogous",  # complementary, analogous, triadic, split-complementary, monochromatic
    contrast=4.5  # WCAG contrast ratio
)

print(palette.hex_codes)
# ['#0066ff', '#6699ff', '#99ccff', '#ccffff', '#ffffcc']

# Access palette properties
print(palette.primary)       # '#0066ff'
print(palette.secondary)     # '#ffffff'
print(palette.accent)        # Generated accent color
print(palette.contrast_ratio) # 4.5
print(palette.is_accessible) # True if meets WCAG AA
```

## Template System

### Template Directory Structure
```
templates/
├── brand/
│   ├── color-palette.json     # Color palette template
│   ├── typography.json        # Typography system template
│   └── brand-guidelines.json  # Full brand guidelines template
├── social/
│   ├── instagram-post.json    # Instagram post template
│   ├── instagram-story.json   # Instagram Story template
│   ├── twitter-post.json      # Twitter post template
│   └── linkedin-post.json     # LinkedIn post template
├── marketing/
│   ├── flyer.json             # Flyer template
│   ├── poster.json            # Poster template
│   └── business-card.json     # Business card template
└── elements/
    ├── logo-position.json     # Logo placement template
    ├── text-layout.json       # Text layout template
    └── grid-system.json       # Grid system template
```

### Using Templates
```python
from graphic_design import GraphicDesign

gd = GraphicDesign()

# Load and apply template
template = gd.load_template("social/instagram-post")
result = gd.apply_template(template, {
    "text": "Check out our new product!",
    "brand_color": "#0066ff",
    "accent_color": "#ff6b6b"
}, output_path="post.png")
```

## Brand Asset Creation

### Logo Generation
```python
from graphic_design import GraphicDesign

gd = GraphicDesign()

# Create text-based logo
gd.create_logo(
    text="BRAND",
    style="minimalist",      # minimalist, bold, elegant, playful, monogram
    output_path="logo.png",
    size=(512, 512)
)

# Create monogram logo
gd.create_logo(
    text="BR",
    style="monogram",
    output_path="monogram.png",
    monogram_style="interlocking"
)

# Create wordmark logo
gd.create_logo(
    text="BRAND NAME",
    style="wordmark",
    font="Inter",
    font_size=64,
    output_path="wordmark.png"
)
```

### Color Palette System
```python
from graphic_design import GraphicDesign

gd = GraphicDesign()

# Create palette from base color
palette = gd.create_palette(
    base_color="#0066ff",
    scheme="complementary",
    contrast=4.5
)

# Access all palette colors
for color_name, hex_code in palette.to_dict().items():
    print(f"{color_name}: {hex_code}")

# Generate CSS variables
css = palette.to_css_variables("--primary", "--secondary", "--accent")
print(css)
# :root { --primary: #0066ff; --secondary: #ffffff; --accent: #ff6b6b; }
```

## Social Media Graphics

### Instagram Post
```python
from graphic_design import GraphicDesign

gd = GraphicDesign()

gd.create_social_post(
    platform="instagram",
    text="3 tips for better productivity!\n1. Start with your MITs\n2. Time-block your day\n3. Take real breaks",
    background="#0a0a0f",
    brand_color="#0066ff",
    accent_color="#ff6b6b",
    output_path="instagram_post.png"
)
```

### Instagram Story
```python
gd.create_social_post(
    platform="instagram-story",
    text="Swipe up for exclusive content! 👆",
    background="#1e1e1e",
    brand_color="#00d4ff",
    output_path="instagram_story.png"
)
```

### Twitter Post
```python
gd.create_social_post(
    platform="twitter",
    text="New blog post is live! 🚀\nRead about graphic design principles.\n\n#design #graphty #creative",
    background="#ffffff",
    brand_color="#000000",
    output_path="twitter_post.png"
)
```

### LinkedIn Post
```python
gd.create_social_post(
    platform="linkedin",
    text="Excited to share my new project! 🎯\nBuilding a personal brand through consistent content.\n\nWhat are you working on this week?",
    background="#f5f5f5",
    brand_color="#0066ff",
    output_path="linkedin_post.png"
)
```

## Image Editing Operations

### Resize and Crop
```python
from graphic_design import GraphicDesign

gd = GraphicDesign()

# Load image
image = gd.load_image("photo.jpg")

# Resize to exact dimensions
resized = gd.resize(image, width=1080, height=1080, fit="cover")

# Resize with padding
resized_padded = gd.resize(image, width=1080, height=1080, fit="contain")

# Crop to specific area
cropped = gd.crop(image, x=100, y=100, width=800, height=600)
```

### Filters and Effects
```python
# Apply filter
blurred = gd.apply_filter(image, "blur", radius=5)
sharpened = gd.apply_filter(image, "sharpen", intensity=1.5)
edge_detected = gd.apply_filter(image, "edge-detect")

# Color adjustment
brightened = gd.adjust_brightness(image, amount=0.2)
contrast enhanced = gd.adjust_contrast(image, amount=1.5)
saturated = gd.adjust_saturation(image, amount=1.8)
```

### Background Removal (placeholder)
```python
# This is a placeholder - real implementation would use computer vision
transparent = gd.remove_background(image)
```

## Export Optimization

### Web-Optimized Export
```python
from graphic_design import GraphicDesign

gd = GraphicDesign()

image = gd.load_image("design.png")

# Export with different optimizations
web_png = gd.optimize(image, format="PNG", quality=95)
web_jpeg = gd.optimize(image, format="JPEG", quality=85)
web_webp = gd.optimize(image, format="WebP", quality=80)

# Get file sizes
print(f"PNG: {web_png.size_bytes} bytes")
print(f"JPEG: {web_jpeg.size_bytes} bytes")  
print(f"WebP: {web_webp.size_bytes} bytes")
```

## Testing

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test modules
python -m pytest tests/test_color_palettes.py -v
python -m pytest tests/test_social_posts.py -v
python -m pytest tests/test_image_editing.py -v
python -m pytest tests/test_template_system.py -v

# Integration test
python tests/integration_test.py
```

## Requirements

```
Pillow==10.2.0
cairosvg==2.8.0
numpy==1.26.0
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Missing fonts | Install system fonts or download Google Fonts |
| SVG export issues | Ensure cairosvg is installed and up to date |
| Color mismatch | Check color space (RGB vs CMYK) - programmatic design is RGB-only |
| Memory errors for large images | Reduce dimensions, process in batches |
| Template not found | Verify template directory path in config.yaml |

## License

MIT License - Feel free to modify and distribute.

## Known Limitations

- **Tested**: Color palette generation, social media graphics creation, basic image editing, template system, text layout
- **Untested**: CMYK color output (programmatic design is RGB-only), animated GIF generation, 3D text, 
- **Performance**: Complex layouts with many elements may be slow
- **Font Support**: Requires system fonts or Google Fonts internet access

---