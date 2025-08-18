# AI & Machine Learning Scripts

This directory contains scripts related to artificial intelligence, machine learning models, and AI agent development extracted from blog posts.

## Scripts

### 🥊 `boxing_workout_generator.py`
**Source:** `project-autonomy-1-the-spark-of-intelligence.md`

An AI-powered boxing workout generator using Google Gemini API. This script demonstrates prompt engineering and AI interaction patterns.

**Features:**
- Interactive user input for skill level and preferences
- Structured prompt engineering for consistent AI responses
- Markdown output generation
- Error handling and validation

**Requirements:**
```bash
pip install google-generativeai python-dotenv
```

**Usage:**
```bash
python boxing_workout_generator.py
```

**Environment Setup:**
Create a `.env` file with:
```
GOOGLE_API_KEY="your_gemini_api_key_here"
```

### 🖼️ `cifar10_image_recognition.py`
**Source:** `building-a-simple-image-recognition-model-with-tensorflow.md`

A complete image recognition pipeline using TensorFlow and the CIFAR-10 dataset. Demonstrates CNN architecture and model training.

**Features:**
- Data loading and preprocessing
- CNN model architecture with multiple layers
- Model training and evaluation
- Performance metrics and model saving

**Requirements:**
```bash
pip install tensorflow numpy
```

**Usage:**
```bash
python cifar10_image_recognition.py
```

**Model Architecture:**
- Convolutional layers: 32, 64, 64 filters
- MaxPooling layers for dimensionality reduction
- Dense layers for classification
- 10 output classes (CIFAR-10 categories)

## Key Concepts Demonstrated

### Prompt Engineering
The boxing workout generator showcases effective prompt engineering techniques:
- Clear persona definition
- Structured task specification
- Variable placeholders for personalization
- Formatting requirements for consistent output

### Machine Learning Pipeline
The image recognition script demonstrates a complete ML workflow:
- Data preprocessing and normalization
- Model architecture design
- Training loop implementation
- Model evaluation and saving

### Error Handling
Both scripts include robust error handling:
- API key validation
- File I/O error management
- Model loading verification
- User input validation

## Extension Ideas

### For Boxing Workout Generator:
- Add memory capabilities to track previous workouts
- Implement different AI models for variety
- Create web interface for easier access
- Add workout difficulty progression

### For Image Recognition:
- Implement data augmentation techniques
- Add transfer learning capabilities
- Create real-time prediction interface
- Experiment with different architectures

## Related Blog Posts

1. **Project Autonomy Series** - Building AI agents step by step
2. **TensorFlow Fundamentals** - Introduction to machine learning with Python
3. **AI Development Best Practices** - Code quality and structure guidelines

## Dependencies

Common packages across AI/ML scripts:
```bash
pip install tensorflow google-generativeai python-dotenv numpy pandas matplotlib
```
