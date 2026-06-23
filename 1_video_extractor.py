import cv2 
import os

def extract_frames(video_path, skip_seconds=1):
    
    video = cv2.VideoCapture(video_path)
    fps = video.get(cv2.CAP_PROP_FPS)
    if fps == 0:
        print("error while reading the file.")
        return
        
    frames_to_skip = int(fps * skip_seconds)
    frame_count = 0

    while True:
        success, frame = video.read()
        
        if not success:
            break 
        # since video ended
            
        #if its a frame we want to keep 
        if frame_count % frames_to_skip == 0:
            
            timestamp_ms = video.get(cv2.CAP_PROP_POS_MSEC)
            timestamp_sec = timestamp_ms / 1000.0
            
            #opencv reads in bgr , but i need in rgb for clip 
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            yield frame_rgb, timestamp_sec
            
        frame_count += 1
        
    video.release()

if __name__ == "__main__":
    print("waiting for main")
