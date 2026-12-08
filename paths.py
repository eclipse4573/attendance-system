import os
import sys

#pyinstaller unpacks the bundled files into a temp folder and deletes it when the app closes.
#so the files the app only reads (icons, the cascade) and the files it writes (database, images,
#csv) cannot live in the same place any more.

if getattr(sys, 'frozen', False): #frozen is True only inside the built exe.
    RESOURCE_DIR = sys._MEIPASS #the temp folder pyinstaller unpacked into.
    DATA_DIR = os.path.dirname(sys.executable) #right next to the exe, so the data survives a restart.
else:
    RESOURCE_DIR = os.path.dirname(os.path.abspath(__file__)) #running from source, everything is in the project folder.
    DATA_DIR = RESOURCE_DIR

DB_PATH = os.path.join(DATA_DIR, 'Attendance_System.db')
CLASSIFIER_PATH = os.path.join(DATA_DIR, 'classifier.xml')
STUDENT_IMAGES = os.path.join(DATA_DIR, 'student_images')
ATTENDANCE_DIR = os.path.join(DATA_DIR, 'attendance')

def app_image_path(name): #one helper, so every icon path is built the same way.
    return os.path.join(RESOURCE_DIR, 'app_images', name)

def cascade_path(): #opencv 5 stopped shipping the xml inside the package, so the project keeps its own copy and falls back to the package for opencv 4.
    local = os.path.join(RESOURCE_DIR, 'haarcascade_frontalface_default.xml')
    if os.path.exists(local):
        return local
    import cv2
    return cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
