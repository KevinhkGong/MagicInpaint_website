from PIL import Image

bad_files = ["static/images/crossid.png", "static/images/pipeline.png"]

for f in bad_files:
    img = Image.open(f).convert("RGBA")
    fixed = f.replace(".png", "_fixed.png")
    img.save(fixed, "PNG")
    print(f"Saved fixed version: {fixed}")
