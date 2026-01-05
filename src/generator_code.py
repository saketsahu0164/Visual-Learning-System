import google.generativeai as genai
import os
import re
from dotenv import load_dotenv

# Load API Key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("❌ API Key missing! Make sure GOOGLE_API_KEY is in your .env file.")

# Configure the client with the API key
genai.configure(api_key=api_key)

def load_style_profile():
    """Reads the manual research file to guide the AI."""
    try:
        with open("research/style_profile.txt", "r") as f:
            return f.read()
    except FileNotFoundError:
        return "Background: Dark. Animation: Simple lines."

def clean_python_code(text):
    """
    Robust cleaning using Regex to strip Markdown and whitespace.
    """
    # Pattern to find content inside ```python ... ``` or just ``` ... ```
    pattern = r"```(?:python)?\s*(.*?)```"
    match = re.search(pattern, text, re.DOTALL)
    
    if match:
        code = match.group(1)
    else:
        # If no markdown tags found, assume the whole text is code
        code = text
        
    return code.strip()

def generate_manim_code(script_json):
    """
    Converts Script JSON -> Manim Python Code
    
    Args:
        script_json (str): JSON string containing the script details
        
    Returns:
        str: Generated Manim Python code
        
    Note:
        CRITICAL SYNTAX RULES (Prevent Errors):
        1. **Imports:** Start with `from manim import *`.
        2. **Class:** Define strictly `class VideoScene(Scene):`.
        3. **Construct:** Use `def construct(self):`.
        4. **Animations:** 
           - Use `Create(mobject)` for shapes/lines. (Do NOT use ShowCreation).
           - Use `Write(text)` for text.
        5. **Grouping:** Use `VGroup()` to arrange elements easily.
        6. **Timing:** Use `self.wait(2)` between animations so the video isn't too fast.
        7. **Fonts:** Do NOT specify a font argument. Use default fonts to prevent OS errors.
        
        STYLE GUIDELINES:
        {style_profile}
        
        INPUT SCRIPT JSON:
        {script_json}
        
        OUTPUT:
        Return ONLY the Python code. No text explanations. No comments.
    """
    
    try:
        # Initialize the model
        model = genai.GenerativeModel('gemini-2.5-flash-001')
        print("🔍 Using model: gemini-2.5-flash-001 for code generation")
        
        # Generate content
        response = model.generate_content(system_prompt)
        
        # Clean the output
        clean_code = clean_python_code(response.text)
        
        # Final Validation: Ensure it looks like a Manim script
        if "class VideoScene" not in clean_code or "def construct" not in clean_code:
            raise ValueError("AI generated invalid Manim code structure.")
            
        return clean_code

    except Exception as e:
        import traceback
        print(f"❌ Code Gen Error: {e}")
        print(f"🔍 Error details: {traceback.format_exc()}")
        # Using gemini-2.5-flash-001 model (updated to use the correct model name)
        model = genai.GenerativeModel('gemini-2.5-flash-001')
        print("🔍 Using model: gemini-2.5-flash-001 for code generation")
        return """
from manim import *

class VideoScene(Scene):
    def construct(self):
        title = Text("Error Generating Scene", color=RED)
        details = Text("Please check the logs.", font_size=24).next_to(title, DOWN)
        self.add(title, details)
        self.wait(2)
"""