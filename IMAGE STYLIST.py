import requests
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIO
from config import HF_API_KEY

TEXT2IMG_URL = "https://api-inference.huggingface.co/models/prompthero/openjourney"
HEADERS = {"Authorization": f"Bearer {HF_API_KEY}"}

def generate_image_from_text(prompt):
    payload = {"inputs": prompt}
    response = requests.post(TEXT2IMG_URL, headers=HEADERS, json=payload)
    response.raise_for_status()
    return Image.open(BytesIO(response.content))

def post_process_image_from_text(prompt):
    return generate_image_from_text(prompt)

def daylight_effect(image):
    image = ImageEnhance.Brightness(image).enhance(1.3)
    image = ImageEnhance.Contrast(image).enhance(1.1)
    image = image.filter(ImageFilter.GaussianBlur(radius=1.0))
    return image

def night_mood_effect(image):
    image = ImageEnhance.Contrast(image).enhance(1.4)
    image = ImageEnhance.Brightness(image).enhance(0.8)
    image = image.filter(ImageFilter.GaussianBlur(radius=0.5))
    return image

def main():
    prompt = input(" Enter a creative text description (e.g., 'magical forest at sunrise'): ").strip()
    print(" Generating image from prompt...")

    try:
        base_image = generate_image_from_text(prompt)
    except Exception as e:
        print(f" Failed to generate image: {e}")
        return

    print(" Applying Daylight Edition...")
    daylight_img = daylight_effect(base_image)
    daylight_filename = f"{prompt.replace(' ', '_')}_daylight.png"
    daylight_img.save(daylight_filename)

    print(" Applying Night Mood...")
    night_img = night_mood_effect(base_image)
    night_filename = f"{prompt.replace(' ', '_')}_night.png"
    night_img.save(night_filename)

    print(" Images saved:")
    print(f" - {daylight_filename}")
    print(f" - {night_filename}")

    print(" Displaying both versions...")
    daylight_img.show()
    night_img.show()

if __name__ == "__main__":
    main()
