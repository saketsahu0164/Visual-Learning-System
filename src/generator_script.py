import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("❌ API Key missing! Make sure GOOGLE_API_KEY is in your .env file.")

# Configure the client with the API key
genai.configure(api_key=api_key)

def generate_video_script_free(topic):
    """
    Step 2: Topic -> JSON Script (Using Google Gemini)
    """
    # Using gemini-2.5-flash-001 model (updated to use the correct model name)
    model = genai.GenerativeModel('gemini-2.5-flash-001')
    print("🔍 Using model: gemini-2.5-flash-001 for script generation")
    
    system_prompt = """
    You are a Technical Video Architect.
    
    Your Task: Generate a JSON script for a video on the given topic.
    
    STRICT JSON OUTPUT FORMAT:
    {
      "topic": "string",
      "scenes": [
        {
          "id": 1,
          "narration": "The exact voiceover text to be spoken.",
          "visual_type": "flowchart" | "code" | "diagram",
          "visual_details": "Describe exactly what visual elements appear (e.g. 'Box A connects to Box B').",
          "animation": "Describe movement (e.g. 'Draw arrow from A to B', 'Typewriter text')."
        }
      ]
    }
    
    CONTENT RULES (Style Profile):
    1. Structure: Problem -> Solution -> Real World Application.
    2. Visuals: Use "flowcharts" for logic, "code" for headers, "diagrams" for structures.
    3. Tone: Professional, expert, direct.
    
    IMPORTANT: Return ONLY valid JSON. No markdown ticks (```json). No extra text.
    """
    
    try:
        response = model.generate_content(f"{system_prompt}\n\nTOPIC: {topic}")
        
        # Clean up potential markdown formatting from AI response
        cleaned_text = response.text.replace("```json", "").replace("```", "").strip()
        
        # Verify it's valid JSON
        json.loads(cleaned_text) 
        
        return cleaned_text
        
    except Exception as e:
        import traceback
        print(f"❌ Error generating script: {e}")
        print(f"🔍 Error details: {traceback.format_exc()}")
        return """
        {
          "topic": "Error in Script Generation",
          "scenes": [
            {
              "id": 1,
              "narration": "There was an error generating the script. Please check the logs.",
              "visual_type": "diagram",
              "visual_details": "Error message displayed",
              "animation": "Fade in text"
            }
          ]
        }
        """

# Test it independently
if __name__ == "__main__":
    print(generate_video_script_free("How Web Sockets Work"))