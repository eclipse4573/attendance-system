from tkinter import *
from PIL import Image, ImageTk
import os
from paths import STUDENT_IMAGES

#add_student is not imported any more. the gallery never used it, and importing it pulled the
#whole student form in for nothing.

class ShowGallery:

    def __init__(self, master = None):
        root = Toplevel(master) #create a new window as a child of the main window.
        root.title('Gallery')
        root.geometry('600x600')
        root.config(bg = '#333')

        path = STUDENT_IMAGES

        if not os.path.isdir(path):
            Label(root, text = 'No student images yet.', bg = '#333', fg = 'white').pack(pady = 20)
            return

        #get all files and directories from the specified path.
        files_dir = os.listdir(path)
        # print(files_dir)

        r = 0
        c = 0

        self.photos = [] #list that will store image references.

        for d in files_dir:
            dir_path = os.path.join(path, d)
            if not os.path.isdir(dir_path): #a loose file next to the folders should not stop the gallery.
                continue

            files = os.listdir(dir_path)
            if len(files) == 0: #an empty folder used to crash this.
                print(f'No images in {d}')
                continue

            filepath = os.path.join(dir_path, files[0]) #the first sample is enough for a thumbnail. the old loop ran through every file and only used the last one.

            try:
                image = Image.open(filepath)
                image = image.resize((100, 100)) #resize the image as needed.
                photo = ImageTk.PhotoImage(image)
                self.photos.append(photo) #store reference to avoid garbage collection.

                picture = Label(root, image = photo)
                picture.grid(row = r, column = c, padx = 10, pady = 10)

                Label(root, text = d, bg = '#333', fg = 'white').grid(row = r + 1, column = c, padx = 10)

                c += 1 #move to the next column. this line was missing, so every photo landed on top of the first one.
                if c > 3:
                    c = 0
                    r += 2 #increase by 2 to account for the image and the label.

            except Exception as e:
                print(f'Error Loading Image {d}: {e}')

        if len(self.photos) == 0:
            Label(root, text = 'No student images yet.', bg = '#333', fg = 'white').pack(pady = 20)

        #no mainloop here. the dashboard is already running one, a second one freezes the app.
