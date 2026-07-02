from ultralytics import YOLO
import cv2
import os

def object_detection_task(filepath: str, classes: list[int]):
    """
    Detects target objects in images or videos according to user prompt. 
    
    Args:
        filepath: full filepath of image or video
        classes: list of target classes to be detected (classes are based on COCO dataset)
    """
    
    base_filename = os.path.basename(filepath).split(".")[0]
    model = YOLO(model="yolo26s.pt")
    
    # saved frames
    saved_frames = []

    # Open the video file
    video_path = "videos/C0009.MP4"
    cap = cv2.VideoCapture(video_path)

    # Loop through the video frames
    while cap.isOpened():
        # Read a frame from the video
        success, frame = cap.read()

        if success:
            # Run YOLO26 tracking on the frame, persisting tracks between frames
            results = model.track(frame, persist=True, classes=classes, iou=0.2, conf=0.8)

            # Visualize the results on the frame
            annotated_frame = results[0].plot()

            # Save the annotated frame
            saved_frames.append(annotated_frame)
            
        else:
            # Break the loop if the end of the video is reached
            break

    # Release the video capture object and close the display window
    cap.release()

    height, width, _ = saved_frames[0].shape

    video = cv2.VideoWriter(
        filename=f"detected_{base_filename}.mp4",
        fourcc=cv2.VideoWriter_fourcc(*"mp4v"),
        fps=20,
        frameSize=(width, height)
    )

    for frame in saved_frames:
        video.write(frame)
        
    # video.release()
    cv2.destroyAllWindows()
    