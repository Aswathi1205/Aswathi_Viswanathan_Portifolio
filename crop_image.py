from PIL import Image

def crop_image_top_square(image_path, output_path):
    try:
        img = Image.open(image_path)
        width, height = img.size
        
        # Determine square size (min of width/height)
        size = min(width, height)
        
        # Calculate coordinates for a top-center crop
        # We want to keep the face, which is usually at the top
        left = (width - size) // 2
        top = 0 # Start from very top 
        right = left + size
        bottom = size
        
        # If the image is very tall, maybe move top down a tiny bit? 
        # But 'top=0' is usually safest for headshots in tall photos
        
        img_cropped = img.crop((left, top, right, bottom))
        img_cropped.save(output_path)
        print(f"Successfully cropped image to {output_path}")
    except Exception as e:
        print(f"Error cropping image: {e}")

crop_image_top_square("profile_pic.jpg", "profile_pic_cropped.jpg")
