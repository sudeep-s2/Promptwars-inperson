import os
from PIL import Image, ImageDraw, ImageFont

def generate_frames(count=120, output_dir="public/frames"):
    os.makedirs(output_dir, exist_ok=True)
    width, height = 1920, 1080
    
    for i in range(count):
        # Create a dark background
        img = Image.new('RGB', (width, height), color=(5, 5, 5))
        draw = ImageDraw.Draw(img)
        
        # Draw a simple animated circle that expands/contracts
        progress = i / count
        radius = 200 + (progress * 300)
        
        # Color transition
        r = int(50 + progress * 200)
        g = int(50 + (1-progress) * 100)
        b = int(200 - progress * 150)
        
        left = (width - radius) // 2
        top = (height - radius) // 2
        right = (width + radius) // 2
        bottom = (height + radius) // 2
        
        draw.ellipse([left, top, right, bottom], outline=(r, g, b), width=5)
        
        # Add frame text
        text = f"IPHONE 16 PRO - FRAME {i}"
        draw.text((width//2, height//2 + radius + 50), text, fill=(100, 100, 100))
        
        filename = f"frame_{i}_delay-0.04s.webp"
        img.save(os.path.join(output_dir, filename), "WEBP")
        if i % 20 == 0:
            print(f"Generated {i}/{count} frames")

if __name__ == "__main__":
    try:
        generate_frames()
        print("Successfully generated all placeholder frames.")
    except Exception as e:
        print(f"Error generating frames: {e}")
