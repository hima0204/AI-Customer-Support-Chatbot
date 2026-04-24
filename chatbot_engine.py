import json
import random
import os
from dotenv import load_dotenv
from google import genai
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from sentence_transformers import SentenceTransformer, util

load_dotenv()

# Gemini setup
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

lemmatizer = WordNetLemmatizer()

# Transformer model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load intents
with open("intents.json") as file:
    data = json.load(file)

patterns = []
responses = []

for intent in data["intents"]:
    for pattern in intent["patterns"]:
        patterns.append(pattern)
        responses.append(random.choice(intent["responses"]))

pattern_embeddings = model.encode(patterns, convert_to_tensor=True)

last_topic = None


def preprocess(text):
    tokens = word_tokenize(text.lower())
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    return " ".join(tokens)


def semantic_match(message):

    clean = preprocess(message)

    user_embedding = model.encode(clean, convert_to_tensor=True)

    scores = util.cos_sim(user_embedding, pattern_embeddings)[0]

    best_index = scores.argmax().item()
    best_score = scores[best_index].item()

    if best_score > 0.45:
        return responses[best_index]

    return None


def gemini_reply(message):

 def gemini_reply(message):

    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=message
        )

        if response.text:
            return response.text.strip()

        return smart_fallback(message)

    except Exception as e:
        print("Gemini Error:", e)
        return smart_fallback(message)


def get_response(message):

    print("USER MESSAGE:", message)

    reply = semantic_match(message)

    if reply:
        print("Semantic match used")
        return reply

    print("Fallback used")
    return smart_fallback(message)
def smart_fallback(message):

    msg = message.lower()

    print("Fallback message:", msg)

    if "company" in msg or "choose" in msg:
        return "Customers choose our company for quality products, dependable service, and responsive customer support."

    elif "product" in msg:
        return "We offer electronics, accessories, and reliable products."

    elif "price" in msg or "cost" in msg:
        return "We provide affordable, mid-range, and premium pricing options."

    elif "delivery" in msg:
        return "Delivery timelines depend on your location and product availability."

    return "I'm here to help."