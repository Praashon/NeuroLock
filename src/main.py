import cv2
from vision import AI_Vision

# Initializing the Brain
vision_bot = AI_Vision()

# Initilizing the Camera (0 = default camera)
cam = cv2.VideoCapture(0)

print("---NeuroLock Proto---")
print("Press 'q' to quit.")

# Infinite Loop
while True:
    # 1.Read frame from Camera
    success, frame = cam.read() #success: True/False, 'frame': Actual Image

    if not success:
        print("Error, Camera not found!")
        break

    # 2.Flipping the Camera 
    frame = cv2.flip(frame, 1) #Mirror: looks more 'NATURAL'

    # 3.Asking Vision Bot to analyse the frame
    gaze_ratio = vision_bot.get_gaze_ratio(frame)

    # 4.Displaying Logic on Screen

    print(f"Gaze Value: {gaze_ratio:.3f}")
    if gaze_ratio:
        # Text based on Math
        if gaze_ratio < 0.34:
            text = "Looking RIGHT"
            color = (0,0,255) #Red
        elif gaze_ratio > 0.66:
            text = "Looking LEFT"
            color = (0,0,255)
        else:
            text = "FOCUSED"
            color =(0,255,0)

        # Text on Video
        cv2.putText(frame, text, (50, 100), cv2.FONT_HERSHEY_PLAIN, 3, color, 3)
        cv2.putText(frame, f"Ratio: {gaze_ratio:.2f}", (50,50), cv2.FONT_HERSHEY_PLAIN, 2, (255,255,0), 2)

    # 5.Showing Windows
    cv2.imshow("NeuroLock Dev View", frame)

    # 6.Quit Logic
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

#Relesing Camera and Closing Window
cam.release()
cv2.destroyWindow()