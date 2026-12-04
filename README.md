# diag-streak

Extracts the main diagonal of an image and stretches it into a vertical color gradient profile.

## How it Works

1. Generates a synthetic test image with a varied color gradient and a diagonal stripe.
2. Extracts pixels along the top-left to bottom-right diagonal.
3. Reshapes and stretches the extracted 1-pixel-wide line vertically to visualize the gradient transition.
4. Saves the output to disk as `diagonal_gradient.png` (fully headless-compatible).

## Running the Project

Install the dependencies:
```bash
pip install -r requirements.txt
```

Run the script:
```bash
python main.py
```