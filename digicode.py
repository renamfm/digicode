"""Digicode: render text using the Digimon Digicode Font.

This script generates a PNG image with text rendered using the
real font stored in digimoji.ttf.
"""

from pathlib import Path
import sys

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError as exc:
    raise SystemExit(
        "Missing dependency: install pillow with 'python -m pip install pillow'"
    ) from exc

FONT_FILE = Path(__file__).resolve().parent / "digimoji.ttf"

PREVIEW_MAP = {
    "a": "ᗩ", "b": "ᗷ", "c": "ᑕ", "d": "ᗪ", "e": "ᗴ", "f": "ᖴ", "g": "ᘜ",
    "h": "ᕼ", "i": "Ꭵ", "j": "ᒍ", "k": "ᐴ", "l": "ᒪ", "m": "ᗰ", "n": "ᑎ",
    "o": "O", "p": "ᑭ", "q": "ᑫ", "r": "ᖇ", "s": "ᔕ", "t": "ᖶ", "u": "ᑌ",
    "v": "ᐯ", "w": "ᗯ", "x": "᙭", "y": "Ꭹ", "z": "ᘔ",
    "0": "0", "1": "1", "2": "2", "3": "3", "4": "4",
    "5": "5", "6": "6", "7": "7", "8": "8", "9": "9",
    " ": " ", ",": ",", ".": ".", "?": "?", "!": "!",
}


def get_font(font_size: int = 72) -> ImageFont.FreeTypeFont:
    if not FONT_FILE.exists():
        raise FileNotFoundError(
            f"Font not found: {FONT_FILE}\nCheck that the file exists in the repository and is named digimoji.ttf."
        )
    return ImageFont.truetype(str(FONT_FILE), font_size)


def preview_text(message: str) -> str:
    """Generate a terminal preview using a Digicode-like character mapping."""
    return "".join(PREVIEW_MAP.get(ch.lower(), ch) for ch in message)


def render_text_image(
    text: str,
    output_path: Path,
    font_size: int = 72,
    padding: int = 24,
    bg_color: tuple[int, int, int] = (255, 255, 255),
    text_color: tuple[int, int, int] = (0, 0, 0),
) -> Path:
    """Render text to a PNG image using the Digicode font."""
    font = get_font(font_size)
    dummy = Image.new("RGB", (1, 1), bg_color)
    draw = ImageDraw.Draw(dummy)
    bbox = draw.textbbox((0, 0), text, font=font)
    width = bbox[2] - bbox[0] + padding * 2
    height = bbox[3] - bbox[1] + padding * 2

    image = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(image)
    draw.text((padding, padding), text, font=font, fill=text_color)
    image.save(output_path, format="PNG")
    return output_path


def main() -> None:
    print("Welcome to Digicode!")
    print("This script will generate a PNG image using the real Digicode font.")

    while True:
        print("\nChoose an option:")
        print("1 - Generate Digicode image")
        print("0 - Exit")

        choice = input("Option: ").strip()
        if choice == "0":
            print("Goodbye!")
            break

        if choice != "1":
            print("Invalid option. Enter 1 or 0.")
            continue

        message = input("Enter the message: ").strip()
        font_size_input = input("Font size (default 72): ").strip()
        output_name = input("Output file name (default output.png): ").strip()

        if not output_name:
            output_name = "output.png"
        if not output_name.lower().endswith(".png"):
            output_name += ".png"

        try:
            font_size = int(font_size_input) if font_size_input else 72
        except ValueError:
            print("Invalid size. Using 72.")
            font_size = 72

        output_path = Path.cwd() / output_name
        try:
            saved_path = render_text_image(message, output_path, font_size=font_size)
            print(f"Image saved to: {saved_path}")
            print("\nTerminal preview:")
            print(preview_text(message))
        except Exception as exc:
            print(f"Failed to generate image: {exc}")


if __name__ == "__main__":
    main()
