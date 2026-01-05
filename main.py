import os
import sys
import subprocess
import json
import time
from src.generator_script import generate_video_script_free
from src.generator_code import generate_manim_code
from src.utils_tts import get_audio

# --- Config ---
OUTPUT_DIR = "output"
SCRIPT_DIR = os.path.join(OUTPUT_DIR, "scripts")
VIDEO_DIR = os.path.join(OUTPUT_DIR, "videos")
TEMP_DIR = "temp"

def setup_directories():
    os.makedirs(SCRIPT_DIR, exist_ok=True)
    os.makedirs(VIDEO_DIR, exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

def main():
    setup_directories()
    
    print("------------------------------------------------")
    print("   Visual Learning Analysis + Video Synthesis   ")
    print("------------------------------------------------")
    
    # 1. Input Topic
    topic = input("Enter Topic (e.g., 'How TCP Handshake works'): ")
    if not topic.strip():
        print("❌ Error: Topic cannot be empty.")
        return

    # 2. Generate Script (AI)
    print(f"\n[1/3] 🧠 Drafting script for '{topic}'...")
    try:
        script_json_str = generate_video_script_free(topic)
        
        # Save script
        safe_title = "".join(x for x in topic if x.isalnum() or x in " _-").replace(" ", "_")
        script_path = os.path.join(SCRIPT_DIR, f"{safe_title}.json")
        
        with open(script_path, "w") as f:
            f.write(script_json_str)
            
    except Exception as e:
        print(f"❌ Script Generation Failed: {e}")
        return

    # 3. Generate Audio (Optional Pre-fetch)
    # Note: For this simplified version, we let Manim handle timing or silence.
    # If you want audio SYNCED, we would generate it here and pass paths to Manim.
    # For now, we proceed to code generation.

    # 4. Generate Manim Code (AI)
    print(f"[2/3] 👨‍💻 Writing Animation Blueprint...")
    try:
        manim_code = generate_manim_code(script_json_str)
        
        code_path = os.path.join(VIDEO_DIR, f"{safe_title}.py")
        with open(code_path, "w") as f:
            f.write(manim_code)
            
    except Exception as e:
        print(f"❌ Code Generation Failed: {e}")
        return

    # 5. Render Video
    print(f"[3/3] 🎬 Rendering Video (Open 'output/videos' to watch)...")
    
    # Command: manim -pql (Preview Quality, Low Res) for speed. 
    # Use -pqh for High Res.
    cmd = [
        "manim", 
        "-pql", 
        code_path, 
        "VideoScene", 
        "--media_dir", OUTPUT_DIR,
        "--disable_caching" # Failsafe: Forces re-render if code changed
    ]
    
    try:
        subprocess.run(cmd, check=True)
        print(f"\n✨ SUCCESS! Video saved in: {OUTPUT_DIR}/videos/")
    except subprocess.CalledProcessError:
        print(f"\n❌ Rendering Error. Check the Manim logs above.")
    except FileNotFoundError:
        print(f"\n❌ Error: 'manim' command not found. Did you install it?")

if __name__ == "__main__":
    main()