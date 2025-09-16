from moviepy import VideoFileClip
import os

def video_to_gif(video_path, output_path):
    try:
        clip = VideoFileClip(video_path)
        clip.write_gif(output_path)
        print(f"Successfully converted {video_path} to {output_path}")
    except Exception as e:
        print(f"Error converting video to GIF: {e}")

if __name__ == "__main__":
    # Ensure the annotated video exists
    if os.path.exists("data/annotated_video.mp4"):
        video_to_gif("data/annotated_video.mp4", "data/annotated_video.gif")
    else:
        print("Annotated video not found. Please run simulate_data.py and ai_detection.py first.")