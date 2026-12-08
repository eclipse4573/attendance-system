from tkinter import *
from PIL import Image, ImageTk
from add_student import *
from showGallery import *
from trainData import *
from markattendance import *
from showAttendance import *
from paths import *
import os

#make the folders the app writes into, if they are not there yet. paths.py works out where they go.
os.makedirs(STUDENT_IMAGES, exist_ok = True)
os.makedirs(ATTENDANCE_DIR, exist_ok = True)

root = Tk()
root.title('Dashboard')
root.geometry('500x500')
root.config(bg = '#333')

def showgallery():
    ShowGallery(root)

def add_Student():
    stu = Add_Student(root)

def trainData():
    TrainFaces(root)

def markAttendance():
    MarkAttendance(root)

def showAttendance():
    ShowAttendance(root) #passing root so the record window is a child of the dashboard, like the others.

def app_image(name): #one helper, so every icon path is built the same way.
    return PhotoImage(file = app_image_path(name)) #app_image_path knows where the icons sit in the built exe too.

user_image = app_image('user.png')
# user_icon = ImageTk.PhotoImage(user_image)

gallery_image = app_image('picture_gallery.png')
# gallery_icon = ImageTk.PhotoImage(gallery_image)

train_image = app_image('training.png')
# train_icon = ImageTk.PhotoImage(train_image)

recordimg = app_image('record.png')

facerecognitionimage = app_image('mark_attendance.png')

Label(root, text = "", bg = '#333', fg = 'cyan').grid(row = 0, columnspan = 3, padx = 10)

add_button = Button(root, image = user_image, bg = "#333", command = add_Student).grid(row = 1, column = 0, padx = 10)
Label(root, text = "Add Student", bg = '#333', fg = 'cyan').grid(row = 2, column = 0, padx = 10)

gallery_button = Button(root, image = gallery_image, bg = "#333", command = showgallery).grid(row = 1, column = 1, padx = 10)
Label(root, text = "Gallery", bg = '#333', fg = 'cyan').grid(row = 2, column = 1, padx = 10)

train_button = Button(root, image = train_image, bg = "#333", command = trainData).grid(row = 1, column = 2, padx = 10)
Label(root, text = "Train System", bg = '#333', fg = 'cyan').grid(row = 2, column = 2, padx = 10)

recordBtn = Button(root, image = recordimg, bg = "#333", command = showAttendance).grid(row = 1, column = 3)
Label(root, text = "Show Attendance", bg = '#333', fg = 'cyan').grid(row = 2, column = 3, padx = 10)

Label(root, text = "", bg = '#333', fg = 'cyan').grid(row = 3, columnspan = 3, padx = 10)

facerecognitionbutton = Button(root, image = facerecognitionimage, bg = '#333', command = markAttendance, fg = 'cyan').grid(row = 4, columnspan = 3, padx = 10)
Label(root, text = "Mark Attendance", bg = '#333', fg = 'cyan').grid(row = 5, columnspan = 3, padx = 10)

#can is canvas.

root.mainloop()
