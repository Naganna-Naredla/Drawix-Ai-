

import nltk
import requests
from nltk.tokenize import sent_tokenize
from PIL import Image
import matplotlib.pyplot as plt
import io

# Download tokenizer
nltk.download('punkt')

# -----------------------------
# STEP 1: Input
# -----------------------------
text = input("Enter your story:\n")

# -----------------------------
# STEP 2: Split into scenes
# -----------------------------
sentences = sent_tokenize(text)

print("\nDetected Scenes:")
for i, s in enumerate(sentences):
    print(f"{i+1}. {s}")

# -----------------------------
# STEP 3: Prompt Engineering
# -----------------------------
def generate_prompt(sentence):
    return f"Highly detailed cinematic scene of {sentence}, realistic, 4k, dramatic lighting"

prompts = [generate_prompt(s) for s in sentences]

# -----------------------------
# STEP 4: Image Generation API
# -----------------------------
API_URL =  "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
HEADERS = {
    "Authorization": "Bearer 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"
}

def generate_image(prompt):
    response = requests.post(API_URL, headers=HEADERS, json={"inputs": prompt})
    
    if response.status_code != 200:
        print("Error:", response.text)
        return None
    
    return Image.open(io.BytesIO(response.content))

# -----------------------------
# STEP 5: Generate Images
# -----------------------------
images = []

for i, prompt in enumerate(prompts):
    print(f"\nGenerating Scene {i+1}...")
    img = generate_image(prompt)
    
    if img:
        filename = f"scene_{i+1}.png"
        img.save(filename)
        print("Saved:", filename)
        images.append(img)

# -----------------------------
# STEP 6: Display Storyboard
# -----------------------------
for i, img in enumerate(images):
    plt.imshow(img)
    plt.title(f"Scene {i+1}")
    plt.axis("off")
    plt.show()