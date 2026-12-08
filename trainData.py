import os
from tkinter import *
import numpy as np
from PIL import Image
import cv2
import cv2.face
from tkinter import messagebox
from paths import STUDENT_IMAGES, CLASSIFIER_PATH

class TrainFaces():
    def __init__(self, master = None): #master keeps this window on top of the dashboard.
        win = Toplevel(master) #creates a new active window and leaves the dashboard running.
        win.title('Train Student Images')
        win.geometry('300x300')
        win.config(bg = '#333')
        Button(win, text = 'TRAIN STUDENT DATA', bg = '#333', fg = 'cyan', command = lambda: self.trainSampleFaces()).pack()

    def trainSampleFaces(self):
        path = STUDENT_IMAGES
        print(path)

        if not os.path.isdir(path):
            messagebox.showerror('training', 'No student_images folder yet. Add a student first.')
            return

        directories = os.listdir(path)
        print(directories)

        faces = []
        names = []

        for d in directories:
            dirPath = os.path.join(path, d)
            if os.path.isdir(dirPath):
                print(d, ">>>>>>>>>>")
                id = d.rsplit('_', 1) #rsplit from the right, so a name that has an underscore in it still gives the right id.
                print(id)
                if len(id) != 2 or not id[1].isdigit(): #a folder that is not Name_ID, skip it instead of crashing.
                    print('skipping', d)
                    continue
                for image in os.listdir(dirPath):
                    print(image)
                    file_path = os.path.join(dirPath, image)
                    try:
                        img = Image.open(file_path).convert('L')
                    except Exception as e:
                        print(f'Error Loading Image {image}: {e}') #a stray file in the folder should not stop the training.
                        continue
                    imageNP = np.array(img, "uint8")
                    # print(imageNP)
                    faces.append(imageNP)
                    names.append(int(id[1])) #one id for every single image. the two lists have to be the same length, the old break trained on one image per student.
                    cv2.imshow('Training', imageNP)
                    cv2.waitKey(1) #without a waitKey the training window never actually draws.

        if len(faces) == 0:
            messagebox.showerror('training', 'No images found to train on.')
            cv2.destroyAllWindows()
            return

        names = np.array(names)

            #train.
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, names)
        clf.write(CLASSIFIER_PATH)
        messagebox.showinfo('training', f'completed on {len(faces)} images')
        cv2.destroyAllWindows()
