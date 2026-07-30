import os
from groq import Groq
from dotenv import load_dotenv
import base64

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")
def extract_name(text):
    # Remove thinking tags if present
    if "</think>" in text:
        start = text.find("</think>")
        text = text[start + len("</think>"):].strip()
    # Remove asterisks and clean up
    text = text.replace("*", "").strip()
    # Take just the first line
    first_line = text.split("\n")[0].strip()
    return first_line

def clean_response(text):
    if "CONSTELLATION NAME:" in text:
        idx = text.find("CONSTELLATION NAME:")
        return text[idx:].strip()
    if "</think>" in text:
        start = text.find("</think>")
        return text[start + len("</think>"):].strip()
    return "Could not identify constellation. Please try a clearer image."

def identify_constellation(image_path):
    base64_image = encode_image(image_path)
    
    # Step 1 - just get the name
    name_response = client.chat.completions.create(
        model="qwen/qwen3.6-27b",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "What is the name of the constellation in this image? Reply with just the name, nothing else."
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        }
                    }
                ]
            }
        ],
        max_tokens=500,
        temperature=0.3,
        top_p=1,
        stream=False,
        stop=None
    )
    
    raw_name = name_response.choices[0].message.content
    constellation_name = extract_name(raw_name)
    print("Identified:", constellation_name)
    
    # Step 2 - get full info using just text
    info_response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"""Tell me about the constellation {constellation_name} in this exact format:

CONSTELLATION NAME: {constellation_name}
WHAT YOU SEE: [2 sentences describing the star pattern]
THE STORY: [3 sentences about mythology]
BEST TIME TO SEE FROM INDIA: [1 sentence]
WHO DISCOVERED IT: [1 sentence]
FUN FACT: [1 amazing fact]"""
            }
        ],
        max_tokens=1000,
        temperature=0.3
    )
    
    return info_response.choices[0].message.content
    


if __name__ == "__main__":
    image_path = input("Enter path to your sky image: ")
    result = identify_constellation(image_path)
    print("\n🌟 Constellation Finder 🌟")
    print("="*40)
    print(result)