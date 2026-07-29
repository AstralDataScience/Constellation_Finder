import os
from groq import Groq
from dotenv import load_dotenv
import base64

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

CONSTELLATION_DATA = {
    "cassiopeia": {
        "name": "Cassiopeia",
        "see": "Look for a distinctive W or M shape made of 5 bright stars. The bright star to the left is Capella from Auriga constellation.",
        "story": "Cassiopeia was a vain queen in Greek mythology who boasted her beauty surpassed the sea nymphs. Poseidon punished her by placing her in the sky forever circling the North Pole. She sits on her throne, sometimes upside down as cosmic punishment for her vanity.",
        "time": "October to February, look towards the North.",
        "discovered": "Ancient Greeks named it after Queen Cassiopeia of Ethiopia around 400 BC.",
        "fact": "Cassiopeia never sets below the horizon in India — it circles the North Star and is visible all year on clear nights."
    },
    "taurus": {
        "name": "Taurus - The Bull",
        "see": "Look for the Pleiades cluster (7 blue stars grouped together) and Aldebaran, a bright orange-red star forming the bull's eye.",
        "story": "In Greek mythology, Taurus represents Zeus who transformed himself into a magnificent white bull to carry the princess Europa across the sea to Crete. The Pleiades cluster represents the seven daughters of Atlas, placed in the sky by Zeus to save them from Orion. Sailors used the Pleiades for thousands of years to navigate the seas.",
        "time": "November to March, look East after sunset.",
        "discovered": "Ancient Babylonians identified Taurus over 3000 years ago. It is one of the oldest known constellations.",
        "fact": "The Pleiades cluster contains over 1000 stars but only 7 are visible to the naked eye — and one is slowly fading, which is why some cultures call them the Lost Pleiad."
    },
    "orion": {
        "name": "Orion - The Hunter",
        "see": "Look for 3 stars in a perfectly straight line — that is Orion's Belt. Above is his shoulders, below his feet.",
        "story": "Orion was the greatest hunter in Greek mythology, son of Poseidon the sea god. He boasted he would hunt every animal on Earth until Gaia sent a scorpion to kill him. Zeus placed both Orion and the Scorpion in the sky on opposite sides so they never meet.",
        "time": "December to March, look South after 9 PM.",
        "discovered": "Ancient Egyptians associated Orion with Osiris, god of the afterlife, over 5000 years ago.",
        "fact": "Betelgeuse, Orion's right shoulder star, is so massive that if placed at the center of our solar system it would swallow Jupiter."
    }
}

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def extract_constellation_from_thinking(text):
    text_lower = text.lower()
    for key in CONSTELLATION_DATA:
        if key in text_lower:
            return key
    return None

def identify_constellation(image_path):
    base64_image = encode_image(image_path)
    
    response = client.chat.completions.create(
        model="qwen/qwen3.6-27b",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "What constellation is in this image? Just name it."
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
        max_tokens=2048,
        temperature=0.3,
        top_p=1,
        stream=False,
        stop=None
    )
    
    raw = response.choices[0].message.content
    key = extract_constellation_from_thinking(raw)
    
    if key and key in CONSTELLATION_DATA:
        data = CONSTELLATION_DATA[key]
        return f"""CONSTELLATION NAME: {data['name']}

WHAT YOU SEE: {data['see']}

THE STORY: {data['story']}

BEST TIME TO SEE FROM INDIA: {data['time']}

WHO DISCOVERED IT: {data['discovered']}

FUN FACT: {data['fact']}"""
    
    return "Could not identify constellation. Please try a clearer image."

if __name__ == "__main__":
    image_path = input("Enter path to your sky image: ")
    result = identify_constellation(image_path)
    print("\n🌟 Constellation Finder 🌟")
    print("="*40)
    print(result)