# test_api.py
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("❌ API Key missing! Make sure GOOGLE_API_KEY is in your .env file.")

# Configure the client with the API key
genai.configure(api_key=api_key)

try:
    # List all available models
    print("🔍 Listing available models...")
    models = genai.list_models()
    
    print("\n📋 Available models and their supported methods:")
    for model in models:
        print(f"\nModel: {model.name}")
        print(f"Display Name: {model.display_name}")
        print("Supported Methods:", ", ".join(method for method in model.supported_generation_methods))
        
        # Test if this model supports generateContent
        if 'generateContent' in model.supported_generation_methods:
            print("✅ Supports generateContent")
            
            # Try to generate content with this model
            try:
                model_instance = genai.GenerativeModel(model.name.split('/')[-1])
                response = model_instance.generate_content("Hello, can you respond with 'Test successful'?")
                print(f"Test response: {response.text}")
            except Exception as e:
                print(f"❌ Error testing model: {str(e)}")
        else:
            print("❌ Does not support generateContent")
    
    # Test with the recommended model
    print("\n🔍 Testing with recommended model: gemini-pro")
    model = genai.GenerativeModel('gemini-pro')
    response = model.generate_content("Hello, can you respond with 'Test successful'?")
    print(f"Response from gemini-pro: {response.text}")
    
except Exception as e:
    print(f"❌ An error occurred: {str(e)}")
    print("\n💡 Troubleshooting tips:")
    print("1. Make sure your API key is valid and has the necessary permissions")
    print("2. Check the Google AI API status at https://status.cloud.google.com/")
    print("3. Try updating the google-generativeai package: pip install --upgrade google-generativeai")
    print("4. Check the documentation for the correct model name: https://ai.google.dev/models/gemini")