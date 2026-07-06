from camera_enroll import CameraManager


camera = CameraManager()

if camera.start_camera():
    camera.show_preview()