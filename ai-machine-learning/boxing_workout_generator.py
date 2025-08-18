# Boxing Workout Generator - AI-Powered Personal Trainer
# Source: project-autonomy-1-the-spark-of-intelligence.md
# Description: AI-powered boxing workout generator using Google Gemini API

import os
from datetime import datetime

import google.generativeai as genai
from dotenv import load_dotenv


def main():
    """
    Main function to run the AI Boxing Workout Generator.
    """
    # --- 1. Configuration ---
    # Load the secret API key from the .env file
    load_dotenv()

    try:
        # Configure the Gemini API with the loaded key
        genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
    except TypeError:
        print(
            "❌ ERROR: GOOGLE_API_KEY not found. Make sure you have a .env file with your key."
        )
        return

    # --- 2. User Input ---
    print("🥊 Welcome to the AI Boxing Workout Generator! 🥊")
    skill_level = input("Enter your skill level (Beginner, Intermediate, Advanced): ")
    duration_minutes = input("Enter workout duration in minutes (e.g., 30, 45, 60): ")
    focus = input(
        "Enter your focus for today (e.g., Footwork, Power Punching, Endurance): "
    )

    if not all([skill_level, duration_minutes, focus]):
        print("❌ ERROR: All fields are required. Please try again.")
        return

    print(
        f"\n🔥 Generating a {skill_level} workout for {duration_minutes} minutes focused on {focus}... Stand by."
    )

    # --- 3. Prompt Engineering ---
    # This is the blueprint for the AI's response.
    prompt = f"""
    You are an elite, world-class boxing coach. Your task is to create a unique, structured, and challenging boxing workout based on my specifications.
    Do not use the web, generate this based on your expert internal knowledge.

    **Fighter Profile:**
    - Skill Level: {skill_level}
    - Workout Duration: {duration_minutes} minutes
    - Primary Focus: {focus}

    **Workout Structure Requirements:**
    - Output must be in Markdown format.
    - Start with a motivating H1 title for the workout.
    - Create sections using H2 headings for: Warm-Up, Shadow Boxing, Heavy Bag Drills (or Bodyweight Drills if no bag is needed), Conditioning, and Cool-Down.
    - Under each section, list specific exercises or drills as bullet points.
    - For each drill, specify the number of rounds, round duration, and rest period (e.g., "* Jab-Cross-Hook (3 rounds x 3 minutes, 1 minute rest)").
    - Conclude with an H2 heading for "Coach's Tip" with a piece of motivational or technical advice.
    """

    # --- 4. AI Model Interaction ---
    # Initialize the generative model
    model = genai.GenerativeModel("gemini-2.5-flash")

    # Generate the workout plan from the prompt
    try:
        response = model.generate_content(prompt)
        workout_text = response.text
    except Exception as e:
        print(f"❌ ERROR: Failed to generate content. Details: {e}")
        return

    # --- 5. File Output ---
    # Create a clean filename
    filename = f"boxing_workout_{focus.replace(' ', '_').lower()}_{datetime.now().strftime('%Y%m%d')}.md"

    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(workout_text)
        print(f"\n✅ SUCCESS! Your personalized workout plan is saved as '{filename}'")
        print("Now go get to work!")
    except OSError as e:
        print(f"❌ ERROR: Failed to save the file. Details: {e}")


if __name__ == "__main__":
    main()
