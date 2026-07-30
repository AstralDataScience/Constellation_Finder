# 🌟 Constellation Finder

An AI-powered tool that identifies constellations from sky photos and tells you everything about them.

## What it does

- Upload any night sky photo
- AI identifies the constellation automatically
- Get the full story — mythology, history, visibility, and fun facts

## How it works

1. You provide a sky image
2. Groq Vision AI (Qwen model) identifies the constellation
3. Groq Text AI writes a detailed explanation
4. Output is clean and structured

## Example Output

CONSTELLATION NAME: Cassiopeia
WHAT YOU SEE: Look for a distinctive W or M shape made of 5 bright stars...
THE STORY: Cassiopeia was a vain queen in Greek mythology...
BEST TIME TO SEE FROM INDIA: October to February, look towards the North
WHO DISCOVERED IT: Ancient Greeks named it around 400 BC
FUN FACT: Cassiopeia never sets below the horizon in India...

## Tech Stack

- Python
- Groq API (Vision + Text)
- Qwen 3.6 27B (image recognition)
- Llama 3.3 70B (information generation)

## Setup

1. Clone the repo
2. Install dependencies
3. Add your Groq API key to `.env`
4. Run the script

```bash
pip install groq python-dotenv
python main.py
```

## Built by

Prabu — exploring the intersection of AI and astronomy