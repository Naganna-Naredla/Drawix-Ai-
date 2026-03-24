from textblob import TextBlob
import pyttsx3

# -----------------------------
# Step 1: Take Input
# -----------------------------
text = input("Enter your text: ")
text_lower = text.lower()

# -----------------------------
# Step 2: Sentiment Analysis
# -----------------------------
analysis = TextBlob(text)
polarity = analysis.sentiment.polarity

# -----------------------------
# Step 3: Emotion Detection
# -----------------------------
if any(word in text_lower for word in ["wow", "amazing", "awesome", "fantastic"]):
    emotion = "Excited"

elif any(word in text_lower for word in ["happy", "great", "good", "love"]):
    emotion = "Happy"

elif any(word in text_lower for word in ["sad", "bad", "unhappy", "depressed"]):
    emotion = "Sad"

elif any(word in text_lower for word in ["angry", "hate", "furious"]):
    emotion = "Angry"

elif any(word in text_lower for word in ["frustrated", "annoyed", "irritated"]):
    emotion = "Frustrated"

elif any(word in text_lower for word in ["please", "kindly", "sorry"]):
    emotion = "Polite"

elif "?" in text:
    emotion = "Inquisitive"

else:
    # fallback using polarity
    if polarity > 0.3:
        emotion = "Happy"
    elif polarity < -0.3:
        emotion = "Sad"
    else:
        emotion = "Neutral"

print("Detected Emotion:", emotion)

# -----------------------------
# Step 4: Initialize TTS
# -----------------------------
engine = pyttsx3.init()

# -----------------------------
# Step 5: Voice Modulation
# -----------------------------
if emotion == "Excited":
    engine.setProperty('rate', 210)
    engine.setProperty('volume', 1.0)

elif emotion == "Happy":
    engine.setProperty('rate', 180)
    engine.setProperty('volume', 0.95)

elif emotion == "Sad":
    engine.setProperty('rate', 120)
    engine.setProperty('volume', 0.6)

elif emotion == "Angry":
    engine.setProperty('rate', 190)
    engine.setProperty('volume', 1.0)

elif emotion == "Frustrated":
    engine.setProperty('rate', 140)
    engine.setProperty('volume', 0.7)

elif emotion == "Polite":
    engine.setProperty('rate', 130)
    engine.setProperty('volume', 0.8)

elif emotion == "Inquisitive":
    engine.setProperty('rate', 160)
    engine.setProperty('volume', 0.9)

else:  # Neutral
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 0.85)

# -----------------------------
# Step 6: Save Audio
# -----------------------------
filename = f"{emotion}_output.mp3"
engine.save_to_file(text, filename)
engine.runAndWait()

print("Audio saved as:", filename)