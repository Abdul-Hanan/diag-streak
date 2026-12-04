import numpy as np
import cv2

def create_synthetic_image(width=300, height=300):
    """Generates a synthetic test image with a colorful diagonal pattern."""
    img = np.zeros((height, width, 3), dtype=np.uint8)
    
    # Draw some shapes/gradients so the diagonal has interesting data
    for y in range(height):
        for x in range(width):
            r = int(255 * (x / width))
            g = int(255 * (y / height))
            b = int(255 * ((x + y) / (width + height)))
            img[y, x] = [b, g, r]  # OpenCV uses BGR
            
    # Add a bright diagonal stripe to make it visually obvious
    cv2.line(img, (0, 0), (width - 1, height - 1), (255, 255, 255), thickness=15)
    return img

def main():
    # 1. Create a synthetic test image instead of loading from disk
    print("Generating synthetic test image...")
    original_img = create_synthetic_image(400, 400)
    cv2.imwrite("input_image.png", original_img)
    
    height, width, _ = original_img.shape
    
    # 2. Extract main diagonal pixels from top-left to bottom-right
    # The length of the main diagonal is min(height, width)
    diag_length = min(height, width)
    diagonal_pixels = np.array([original_img[i, i] for i in range(diag_length)], dtype=np.uint8)
    
    # Reshape to a 1-pixel-wide line image (diag_length x 1 x 3)
    diagonal_line = diagonal_pixels.reshape((diag_length, 1, 3))
    
    # 3. Stretch the 1-pixel-wide line vertically to fill a separate output window/image
    # Let's stretch it to a nice display height, e.g., 600 pixels tall, and 100 pixels wide for visibility
    output_height = 600
    output_width = 100
    
    # Resize using nearest neighbor to keep the crisp pixel blocks
    stretched_gradient = cv2.resize(
        diagonal_line, 
        (output_width, output_height), 
        interpolation=cv2.INTER_NEAREST
    )
    
    # 4. Save the result (Headless-safe: no cv2.imshow used)
    output_filename = "diagonal_gradient.png"
    cv2.imwrite(output_filename, stretched_gradient)
    print(f"Success! Saved diagonal profile to {output_filename}")

if __name__ == "__main__":
    main()