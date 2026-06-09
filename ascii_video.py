import cv2

def video_to_ascii(video_path, output_path, width=80):
    # Open the video file
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print("Error: Could not open video.")
        return
    
    ascii_frames = []
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Resize the frame to the specified width while maintaining aspect ratio
        height, original_width = frame.shape[:2]
        aspect_ratio = height / original_width
        new_height = int(width * aspect_ratio)
        resized_frame = cv2.resize(frame, (width, new_height))
        
        # Convert the frame to grayscale
        gray_frame = cv2.cvtColor(resized_frame, cv2.COLOR_BGR2GRAY)
        
        # Map pixel values to ASCII characters
        ascii_frame = ""
        for row in gray_frame:
            for pixel in row:
                ascii_char = get_ascii_char(pixel)
                ascii_frame += ascii_char
            ascii_frame += "\n"
        
        ascii_frames.append(ascii_frame)
    
    cap.release()
    
    # Write the ASCII frames to the output file
    with open(output_path, 'w') as f:
        for frame in ascii_frames:
            f.write(frame + "\n\n")
def get_ascii_char(pixel_value):    
    ascii_chars = "@%#*+=-:. "
    num_chars = len(ascii_chars)
    return ascii_chars[int(pixel_value / 255 * (num_chars - 1))]
# Example usage
video_to_ascii('input_file.mp4', 'output_ascii.txt', width=80)
