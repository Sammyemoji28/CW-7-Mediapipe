
import cv2
import mediapipe as mp

# - setting up mediapipe modules

faceDetection = mp.solutions.face_detection.FaceDetection(0.5)
mp_drawing = mp.solutions.drawing_utils


camera = cv2.VideoCapture(0)

if not camera.isOpened():
        exit()

while True:
    status, frame = camera.read()
    rgbFrame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # - detecting faces
    faceData = faceDetection.process(rgbFrame)

    # - drawing
    if faceData.detections:
        for data in faceData.detections:
            mp_drawing.draw_detection(frame, data)

    if not status:
        break
    cv2.imshow("face detection", frame)
    key = cv2.waitKey(0)
    if key == 32:
        break

camera.release()
cv2.destroyAllWindows()