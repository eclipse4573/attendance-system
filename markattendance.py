from tkinter import *
import cv2
from tkinter import messagebox
import sqlite3
import os
from datetime import date, datetime
import csv

from paths import DB_PATH, CLASSIFIER_PATH, ATTENDANCE_DIR, cascade_path

class MarkAttendance():

    def __init__(self, master = None): #master lets the current window be at the top.

        self.marked = set() #the ids recognised in this run. the old True/False flag only ever allowed one student.
        self.saved = set() #the ids actually written into today's file.

        def capture_face():
            if not os.path.exists(CLASSIFIER_PATH):
                messagebox.showerror('Error', 'classifier.xml not found. Train the student data first.')
                return

            if not os.path.exists(DB_PATH):
                messagebox.showerror('Error', 'No database yet. Add a student first.')
                return

            video_capture = cv2.VideoCapture(0)
            if not video_capture.isOpened():
                messagebox.showerror('Error', 'Camera could not be opened')
                return

            faceCascade = cv2.CascadeClassifier(cascade_path())
            if faceCascade.empty(): #an empty cascade just never finds a face, so stop with a message instead.
                messagebox.showerror('Error', 'haarcascade_frontalface_default.xml could not be loaded.')
                video_capture.release()
                return

            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.read(CLASSIFIER_PATH)

            conn = sqlite3.connect(DB_PATH) #opened once here. a new connection on every frame never gets closed.
            c = conn.cursor()

            while True:
                ret, img = video_capture.read()
                if not ret: #one message and out. the old check put a popup up on every single frame.
                    messagebox.showerror('Error', 'Image Not Found')
                    break
                img = recognize(img, clf, faceCascade, c)
                cv2.imshow('Face Captured', img)
                if cv2.waitKey(1) == 13: #13 is enter, press it to stop.
                    break

            conn.close()
            video_capture.release()
            cv2.destroyAllWindows()

            if len(self.saved) > 0:
                messagebox.showinfo('Attendance', f'Marked {len(self.saved)} student(s)')
            elif len(self.marked) > 0:
                messagebox.showinfo('Attendance', 'Already marked for today')

        def save_attendance(student_name, id):
            today = date.today()
            now = datetime.now().strftime('%H:%M:%S') #just the clock time, the date is already the file name.
            print(f"Date >>>>> {today} {now}")
            os.makedirs(ATTENDANCE_DIR, exist_ok = True)
            filename = os.path.join(ATTENDANCE_DIR, f"{today}.csv") #f - format.
            print(filename)

            already_marked = [] #read today's file first and collect the ids that are in it.
            if os.path.exists(filename):
                with open(filename, 'r', newline = '') as csvfile: #w - write, a - append, r - read.
                    csv_reader = csv.reader(csvfile)
                    for line in csv_reader:
                        if len(line) > 0:
                            already_marked.append(line[0])

            if str(id) in already_marked:
                print('attendance already marked.')
                return False

            needs_heading = (not os.path.exists(filename)) or os.path.getsize(filename) == 0

            with open(filename, 'a', newline = '') as csvfile: #a - append, so the rows written earlier today stay where they are.
                csv_writer = csv.writer(csvfile) #pen = writer.
                if needs_heading:
                    csv_writer.writerow(['Student_ID', 'Student_Name', 'Time'])
                csv_writer.writerow([id, student_name, now])
            return True

        def recognize(img, clf, faceCascade, c):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            feature = faceCascade.detectMultiScale(gray_image, 1.2, 5) #image, scalefactor, neighbor.
            for (x, y, w, h) in feature:
                cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 3) #image, startpoint, endpoint, color, thickness.
                sample = cv2.resize(gray_image[y:y+h, x:x+w], (200, 200)) #same 200x200 the samples were saved in.
                id, predict = clf.predict(sample) #formulas applied.
                confidence = int((1-predict/300)*100) #using a formula to calculate the confidence - (1-predict/300)*100.
                c.execute('Select name from Student where id = ?', (id, )) #? instead of an f-string. tuples cannot contain a single object, they need the comma.

                result = c.fetchone()

                if result:
                    student_name = result[0]
                    print(confidence, student_name)
                    if confidence > 80: # originally > 70.
                        cv2.putText(img, f'Name: {student_name}', (x, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 0, 255), 2) #y-10 so the name stays on screen. fontscale is a decimal (4th argument).
                        if id not in self.marked: #each id gets checked once per run, not once per frame.
                            if save_attendance(student_name, id):
                                self.saved.add(id)
                            self.marked.add(id)
                    else:
                        cv2.putText(img, 'Unknown', (x, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 0, 255), 2)
            return img
        capture_face()
