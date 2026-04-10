import numpy as np
from PIL import Image

def blur_image(image_path, output_path, kernel_size=5):
    # Load image → numpy array
    img = Image.open(image_path)
    arr = np.array(img)
    print(arr)

    # Pad image so edges blur correctly
    pad = kernel_size // 2
    padded = np.pad(arr, ((pad, pad), (pad, pad), (0, 0)), mode='reflect')

    # Output image array
    out = np.zeros_like(arr)

    # Create kernel (all 1s, normalized)
    kernel = np.ones((kernel_size, kernel_size)) / (kernel_size ** 2)

    H, W, _ = arr.shape

    # Slide the kernel across the image
    for i in range(H):
        for j in range(W):
            region = padded[i:i+kernel_size, j:j+kernel_size]
            out[i, j] = (region * kernel[:, :, None]).sum(axis=(0, 1))

    # Save blurred image
    Image.fromarray(out.astype(np.uint8)).save(output_path)
    print("Blurred image saved as:", output_path)


# Run the function
blur_image(r"C:\Users\Admin\Desktop\app\numpy_tasks\image (2).png", "blurred2.png", kernel_size=7)