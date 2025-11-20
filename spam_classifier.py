import os
import sys
import json
import google.generativeai as genai
from google.generativeai.types import HarmCategory, HarmBlockThreshold


try:
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise ValueError("API_KEY environment variable not found.")
    genai.configure(api_key=api_key)
except ValueError as e:
    print(f"Error: {e}")
    print("Please set the API_KEY environment variable before running the script.")
    exit()

def classify_email(email_text: str) -> dict:
    """
    Classifies an email as 'Spam' or 'Not Spam' using the Gemini API.

    Args:
        email_text: The full content of the email to classify.

    Returns:
        A dictionary containing the classification, confidence, and reason.
    """
    # This schema tells the AI exactly what JSON structure to return
    classification_schema = {
        "type": "OBJECT",
        "properties": {
            "classification": {
                "type": "STRING",
                "description": "The classification of the email. Must be either 'Spam' or 'Not Spam'.",
                "enum": ["Spam", "Not Spam"],
            },
            "confidence": {
                "type": "NUMBER",
                "description": "A confidence score between 0.0 and 1.0 for the classification.",
            },
            "reason": {
                "type": "STRING",
                "description": "A brief, one-sentence explanation for the classification decision.",
            },
        },
        "required": ["classification", "confidence", "reason"],
    }
    
    # Initialize the Gemini model
    model = genai.GenerativeModel(
        model_name="gemini-2.5-flash",
    )

    # The prompt instructs the AI on its task
    prompt = f"""
      Analyze the following email content and classify it as 'Spam' or 'Not Spam'. 
      Your response must be in JSON format conforming to the provided schema.
      Provide a confidence score for your classification and a brief, one-sentence reason for your decision.
      
      Email Content:
      ---
      {email_text}
      ---
    """
    
    try:
        # Generate content with the specific JSON response configuration
        response = model.generate_content(
            prompt,
            generation_config={
                "response_mime_type": "application/json",
                "response_schema": classification_schema,
            },
            # Safety settings can be adjusted if needed
            safety_settings={
                HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_NONE,
                HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_NONE,
                HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_NONE,
                HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE,
            }
        )
        
        # The response text will be a JSON object due to our configuration
        return response.candidates[0].content.parts[0].json

    except Exception as e:
        print(f"\nAn error occurred while calling the Gemini API: {e}")
        return None

def main():
    """ The main function to run the command-line interface. """
    print("--- Spam Email Classifier (CLI Version) ---")
    print("Paste your email content below.")
    print("On a new line, press Ctrl+D (macOS/Linux) or Ctrl+Z then Enter (Windows) to finish.")
    print("-" * 45)

    try:
        email_content = sys.stdin.read()
    except KeyboardInterrupt:
        print("\nExiting application.")
        return

    if not email_content.strip():
        print("No input received. Exiting.")
        return

    print("\nAnalyzing email...")
    
    result = classify_email(email_content)
    
    if result:
        classification = result.get('classification')
        confidence = result.get('confidence', 0)
        reason = result.get('reason')

        print("\n--- Classification Result ---")
        print(f"Outcome:     {classification}")
        print(f"Confidence:  {confidence * 100:.1f}%")
        print(f"Reason:      {reason}")
        print("-" * 29)


if __name__ == "__main__":
    main()