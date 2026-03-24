# AI Emppathy Engine & Pitch Visualizer

## Project Overview

This project consists of two AI-powered systems designed to enhance human-AI interaction and automate content visualization:

### 1. Empathy Engine  
An intelligent Text-to-Speech system that detects emotions from text and generates expressive, human-like audio.

### 2. Pitch Visualizer  
A system that converts narrative text into a visual storyboard by generating images for key scenes using AI.

---

## Problem Statement

- Traditional TTS systems lack emotional expression, making interactions feel robotic.
- Creating visual storyboards from text manually is time-consuming and requires design effort.

This project solves both problems using AI-driven pipelines.

---

## Features

### Empathy Engine
- Emotion detection using hybrid approach (rule-based + sentiment analysis)
- Supports multiple emotions:
  - Happy, Excited, Sad, Angry, Frustrated, Polite, Inquisitive, Neutral
- Dynamic voice modulation:
  - Speech Rate
  - Volume
- Generates audio output (.mp3)

### Pitch Visualizer
- Automatic text segmentation into scenes
- Intelligent prompt engineering
- AI-based image generation using HuggingFace models
- Saves images for each scene
- Displays storyboard using matplotlib

---

## Tech Stack

- Python
- TextBlob (Sentiment Analysis)
- pyttsx3 (Text-to-Speech)
- NLTK (Text Processing)
- HuggingFace Inference API (Image Generation)
- Matplotlib and PIL (Visualization)

---

## System Architecture

### Empathy Engine
Text Input → Emotion Detection → Voice Modulation → Audio Output

### Pitch Visualizer
Story Input → Sentence Segmentation → Prompt Engineering → Image Generation → Storyboard

---

## Installation & Setup

### 1. Clone Repository
```bash
git clone <your-repo-link>
cd <project-folder>
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
python -m textblob.download_corpora
```

---

## How to Run

### Run Empathy Engine
```bash
python empathy_engine.py
```

Input: Text  
Output: Emotion and audio file

### Run Pitch Visualizer
```bash
python pitch_visualizer.py
```

Input: Story (3–5 sentences)  
Output: Scene-wise images and storyboard display

---

## API Configuration (Pitch Visualizer)

1. Create account on HuggingFace  
2. Generate Access Token  
3. Enable permission: Make calls to Inference Providers  

Replace in code:
```python
HEADERS = {
    "Authorization": "Bearer YOUR_API_KEY"
}
```

---

## Example Inputs

### Empathy Engine
```
Wow this is amazing!
```
Output: Excited emotion with fast and energetic speech

```
Please help me with this issue
```
Output: Polite emotion with calm and soft speech

### Pitch Visualizer
```
A student was struggling with coding. He practiced daily. Finally, he got a job.
```
Output: Three generated images representing each scene

---

## Design Decisions

- Used hybrid approach for emotion detection combining rules and sentiment analysis
- Applied prompt engineering to improve image generation quality
- Built modular pipeline for easy extension

---

## Future Improvements

- Use transformer-based models for better emotion detection
- Add web-based user interface
- Improve consistency across generated images

---

## Author
Naganna

