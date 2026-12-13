from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[2]
IMAGES = ROOT / "assets" / "images"

# Only assets used by the published page are converted. Source PNG files stay untouched.
FILES = [
    ("Mommys_Playground.png", "Mommys_Playground.webp", 1800),
    ("darkcry_logo.png", "darkcry_logo.webp", 1200),
    ("DarkCry_pastel_logo.png", "DarkCry_pastel_logo.webp", 1600),
    ("mommys_playground_lesson_01_red_yoyo.png", "mommys_playground_lesson_01_red_yoyo.webp", 1400),
    ("mommys_playground_lesson_01_blue_yoyo.png", "mommys_playground_lesson_01_blue_yoyo.webp", 1400),
    ("mommys_playground_lesson_02_red_top.png", "mommys_playground_lesson_02_red_top.webp", 1400),
    ("mommys_playground_lesson_02_blue_top.png", "mommys_playground_lesson_02_blue_top.webp", 1400),
    ("mommys_playground_lesson_03_red_ball.png", "mommys_playground_lesson_03_red_ball.webp", 1400),
    ("mommys_playground_lesson_03_blue_ball.png", "mommys_playground_lesson_03_blue_ball.webp", 1400),
    ("mommys_playground_lesson_04_mommys_love.png", "mommys_playground_lesson_04_mommys_love.webp", 1400),
    ("mommys_playground_lesson_04_heavy_love.png", "mommys_playground_lesson_04_heavy_love.webp", 1400),
]

def save_webp(source: Path, target: Path, max_edge: int) -> None:
    with Image.open(source) as opened:
        image = ImageOps.exif_transpose(opened)
        has_alpha = "A" in image.getbands()
        image = image.convert("RGBA" if has_alpha else "RGB")
        if max(image.size) > max_edge:
            image.thumbnail((max_edge, max_edge), Image.Resampling.LANCZOS)
        image.save(target, "WEBP", quality=84, method=6)

for source_name, target_name, max_edge in FILES:
    source = IMAGES / source_name
    target = IMAGES / target_name
    if not source.is_file():
        raise FileNotFoundError(f"Missing source image: {source}")
    save_webp(source, target, max_edge)
    print(f"{source_name} -> {target_name}: {target.stat().st_size:,} bytes")

# The emblem is displayed at 48x48 CSS pixels. A 192px square export keeps
# it sharp on high-density displays while matching the existing object-fit: cover.
with Image.open(IMAGES / "DarkCry_pastel_logo.png") as opened:
    emblem = ImageOps.exif_transpose(opened)
    emblem = ImageOps.fit(
        emblem.convert("RGBA" if "A" in emblem.getbands() else "RGB"),
        (192, 192),
        method=Image.Resampling.LANCZOS,
        centering=(0.5, 0.5),
    )
    target = IMAGES / "DarkCry_pastel_logo_192.webp"
    emblem.save(target, "WEBP", quality=84, method=6)
    print(f"DarkCry_pastel_logo.png -> {target.name}: {target.stat().st_size:,} bytes")
