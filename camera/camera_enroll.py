import cv2

class CameraManager:
    def __init__(self):
        self.cap = None

    def start_camera(self):
        self.cap = cv2.VideoCapture(0)

        if not self.cap.isOpened():
            print("Camera not detected.")
            return False

        return True

    def capture_image(self):
        while True:
            ret, frame = self.cap.read()

            if not ret:
                break

            cv2.imshow("Live Camera", frame)

            key = cv2.waitKey(1)

            if key == ord("c"):
                cv2.imwrite("captured_faces/captured_face.jpg", frame)
                print("Image Captured!")
                break

            elif key == ord("q"):
                break

        self.cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    camera = CameraManager()

    if camera.start_camera():
        camera.capture_image()