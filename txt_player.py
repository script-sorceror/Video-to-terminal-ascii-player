import os
import time

def play_ascii_video(txt_file_path, fps=30):
    # Calculate how long to hold each frame on screen
    frame_delay = 1.0 / fps

    print("Loading video into memory...")
    with open(txt_file_path, 'r', encoding='utf-8') as f:
        file_content = f.read()

    # Split the file into individual frames. 
    # Change "\n\n" if you used a different separator (like "---")
    frames = file_content.split("\n\n") 
    
    print(f"Loaded {len(frames)} frames. Starting playback in 2 seconds...")
    time.sleep(2)

    # Clear the terminal once before starting
    os.system('cls' if os.name == 'nt' else 'clear')

    try:
        for frame in frames:
            if not frame.strip(): 
                continue # Skip any accidental trailing empty frames
            
            # 1. Print the frame
            print(frame)
            
            # 2. Wait for the precise frame duration
            time.sleep(frame_delay)
            
            # 3. Clear the terminal so the next frame draws over it
            os.system('cls' if os.name == 'nt' else 'clear')

    except KeyboardInterrupt:
        print("\nPlayback paused.")

if __name__ == "__main__":
    TXT_PATH = "output_ascii.txt" # Change to your text file's name
    TARGET_FPS = 160                  # Match this to your original video's FPS
    
    play_ascii_video(TXT_PATH, fps=TARGET_FPS)