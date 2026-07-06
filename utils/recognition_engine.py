from utils.image_input import get_image_from_file, get_image_from_camera


class RecognitionEngine:

    def recognize_from_file(self, image_path):
        image = get_image_from_file(image_path)

        print("Image loaded successfully.")
        print("Next: ArcFace recognition will be called here.")

    def recognize_from_camera(self):
        try:
           image = get_image_from_camera()
        except Exception as e:
           print(e)
           input("Press Enter to exit...")
           return
        image = get_image_from_camera()

        if image is None:
            print("Capture cancelled.")
            return

        print("Image captured successfully.")
        print("Next: ArcFace recognition will be called here.")