import cv2


def get_image_from_file(path):
    image = cv2.imread(path)

    if image is None:
        raise ValueError("Could not read image.")

    return image


def get_image_from_camera():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        raise Exception("Camera not detected.")

    while True:
        ret, frame = cap.read()

        if not ret:
            continue

        cv2.imshow("Press C to Capture | Q to Quit", frame)

        key = cv2.waitKey(1)

        if key == ord("c"):
            cap.release()
            cv2.destroyAllWindows()
            return frame

        elif key == ord("q"):
            cap.release()
            cv2.destroyAllWindows()
            return None