from PIL import Image

def resize_and_crop(image_path, output_path, target_width, target_height):
    img = Image.open(image_path)
    
    # Calculate target aspect ratio
    target_ratio = target_width / target_height
    img_ratio = img.width / img.height
    
    if img_ratio > target_ratio:
        # Image is wider than target. Need to crop width
        new_width = int(target_ratio * img.height)
        offset = (img.width - new_width) // 2
        crop_box = (offset, 0, offset + new_width, img.height)
    else:
        # Image is taller than target. Need to crop height
        new_height = int(img.width / target_ratio)
        offset = (img.height - new_height) // 2
        crop_box = (0, offset, img.width, offset + new_height)
        
    # Crop the image
    img = img.crop(crop_box)
    
    # Resize to exact target dimensions
    img = img.resize((target_width, target_height), Image.Resampling.LANCZOS)
    img.save(output_path)
    print(f"Saved {output_path} with dimensions {target_width}x{target_height}")

# Using the previously generated image which has the Ecolav logo and white uniform
input_img = r"C:\Users\RobsoNobre\.gemini\antigravity\brain\e2219475-7b8c-4754-b925-0f98796aa475\hero_ecolav_white_1773784139077.png"
output_img = r"d:\ecolav\site\images\hero-uniformes.png"

# THIS TIME IT'S 1280x720
resize_and_crop(input_img, output_img, 1280, 720)
