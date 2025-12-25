import cv2
import numpy as np
import mediapipe as mp

class AI_Vision:
    def __init__(self):
        # Load Mediapipe "Face Mesh" from Google's Library
        self.mp_face_mesh = mp.solutions.face_mesh

        # Configuring Face Mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces = 1,
            refine_landmarks = True, #True gives us the IRIS points
            min_detection_confidence = 0.5,
            min_tracking_confidence = 0.5
        ) 

        # Define Eyes Landmarks
        #These are specific ID numbers on the face map for the LEFT eye.
        #33: Inner Core, 133: Outer Core, 468: Iris Core
        self.LEFT_EYE = [33,133,468]
        self.RIGHT_EYE = [362,263,473]
    
    def get_gaze_ratio(self, frame):

        self.gaze_history = []
        self.history_length = 5
        """
        Input: A Webcam Image (frame)
        Output: A number representing where you are looking.
                < 0.5 = Looking Left
                > 0.5 = Looking Right
                None = Face not Detected
        """
        #Convert BRG to RGB (OpenCV -> AI standard)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h,w,_ = frame.shape #Gets the height and width of the window.

        #Process the frame to find face Landmarks
        results = self.face_mesh.process(rgb_frame)

        if results.multi_face_landmarks:
            #Gets the list of 478 landmarks for the first face detection
            mesh_points = results.multi_face_landmarks[0].landmark

            #---MATH TIME---

            # 1.We've to wrap them in np.array so we can do math on them easily
            #Inner Corner (Point 33)
            p_inner = np.array([mesh_points[self.LEFT_EYE[0]].x * w, mesh_points[self.LEFT_EYE[0]].y * h])
            #Outer Corner (Point 133)
            p_outer = np.array([mesh_points[self.LEFT_EYE[1]].x * w, mesh_points[self.LEFT_EYE[1]].y * h])
            #Iris Corner (Point 468)
            p_iris = np.array([mesh_points[self.LEFT_EYE[2]].x * w, mesh_points[self.LEFT_EYE[2]].y * h])

            # 2. Calculating distance using Linear Algebra (Also known as Euclidean Algebra)
            # Distance from Left to Right Corner
            total_eye_width = np.linalg.norm(p_outer - p_inner)
            #Distance from Inner to Iris
            distance_to_iris = np.linalg.norm(p_iris - p_inner)

            # 3.Calculating the Ratio
            ratio = distance_to_iris / total_eye_width
            return ratio
        
        else:
            #If Face is not found
            return None