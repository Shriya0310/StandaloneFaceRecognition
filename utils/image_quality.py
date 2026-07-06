import cv2


class ImageQuality:

    @staticmethod
    def blur_score(image):
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        return cv2.Laplacian(gray, cv2.CV_64F).var()

    @staticmethod
    def is_blurry(image, threshold=50):
        score = ImageQuality.blur_score(image)
        return score < threshold, score