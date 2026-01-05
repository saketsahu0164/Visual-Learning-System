import edge_tts
import asyncio
import os

async def generate_voiceover(text, filename):
    """
    Generates an MP3 voiceover using Microsoft Edge's TTS API.
    """
    # 1. Validation: Ensure text isn't empty
    if not text or not text.strip():
        print("⚠️ Warning: Empty text sent to TTS. Skipping audio generation.")
        return None

    # 2. Setup: Ensure directory exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    # 3. Generation: Use a reliable voice
    # 'en-US-ChristopherNeural' is excellent for technical content.
    voice = "en-US-ChristopherNeural" 
    
    try:
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(filename)
        return filename
    except Exception as e:
        print(f"❌ TTS Error for text '{text[:20]}...': {e}")
        return None

def get_audio(text, output_path):
    """
    Synchronous wrapper for the async TTS function.
    Failsafe: Returns None if audio fails, preventing system crash.
    """
    try:
        if os.path.exists(output_path):
            os.remove(output_path) # cleanup old file
            
        asyncio.run(generate_voiceover(text, output_path))
        
        if os.path.exists(output_path):
            return output_path
        else:
            return None
    except Exception as e:
        print(f"❌ Audio Wrapper Failed: {e}")
        return None