import cv2
import numpy as np


class Lighting:

    @staticmethod
    def brightness(image):
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        return np.mean(gray)

    @staticmethod
    def is_dark(image, threshold=70):
        value = Lighting.brightness(image)
        return value < threshold, value

    @staticmethod
    def enhance(image):
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)

        l, a, b = cv2.split(lab)

        clahe = cv2.createCLAHE(
            clipLimit=2.0,
            tileGridSize=(8, 8)
        )

        l = clahe.apply(l)

        enhanced = cv2.merge((l, a, b))

        return cv2.cvtColor(
            enhanced,
            cv2.COLOR_LAB2BGR
        )