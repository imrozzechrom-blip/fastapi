from PIL import Image
import os
import io

def compress_image(input_path, output_path, target_mb=1, step=5):
    target_size = target_mb * 1024 * 1024
    img = Image.open(input_path)

    # Convert RGBA → RGB (fix for PNG transparency)
    if img.mode == "RGBA":
        img = img.convert("RGB")

    quality = 95

    while quality > 10:
        buffer = io.BytesIO()

        img.save(buffer, format="JPEG", optimize=True, quality=quality)
        size = buffer.getbuffer().nbytes

        print(f"Trying quality={quality} -> size={size/1024/1024:.2f} MB")

        if size <= target_size:
            with open(output_path, "wb") as f:
                f.write(buffer.getvalue())
            print(f"✔ Saved! Final size: {size/1024/1024:.2f} MB")
            return

        quality -= step

    print("❌ Could not reach desired size. Try resizing also.")

input_path = input("Enter the Image Path : ") or r"C:\Users\Admin\Desktop\app\numpy_tasks\paperimage.png"
if input_path:
    output_path = f"compressed_{input_path.split("\\")[-1]}"

    compress_image(
        input_path,
        output_path,         # ← MUST be .jpg or .jpeg
        target_mb=0.3,
        step=5
    )