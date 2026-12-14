from tkinter import *
from PIL import Image, ImageTk
import sqlite3
import os
from tkinter import messagebox
import collect_face_sample
from paths import DB_PATH

class Add_Student(): #to maintain things better. classes are used in big projects.

    def __init__(self, master = None):
        root = Toplevel(master) #Toplevel, not Tk. a second Tk() makes a second event loop and the dashboard stops responding.
        root.title('Add Student')
        root.geometry('220x190')
        root.config(bg = '#333')

        Label(root, text = 'Student Information: ', fg = 'white', bg = '#333').grid(row = 0, columnspan = 2, pady = 15, padx = 50)

        Label(root, text = 'Name: ', fg = 'white', bg = '#333').grid(row = 1, column = 0, padx = 5)
        self.nameTxt = Entry(root, text = '', width = 20, justify = 'center')
        self.nameTxt.grid(row = 1, column = 1, padx = 0, pady = 10)

        Label(root, text = 'Class: ', fg = 'white', bg = '#333').grid(row = 2, column = 0, padx = 5)
        self.classTxt = Entry(root, text = '', width = 20, justify = 'center')
        self.classTxt.grid(row = 2, column = 1, padx = 0, pady = 10)

        #the ID is not typed and not counted in python any more. the database gives it out, so it
        #survives a restart. the old global counter started at 1 again every launch and the IDs
        #stopped matching the trained faces.

        add_student = Button(root, text = "Save Student Data", bg = '#333', fg = 'white', command = lambda:self.sampleData()).grid(row = 4, columnspan = 2, pady = 15)

    def addRecord(self):
        conn = sqlite3.connect(DB_PATH) #will create a database if one doesn't exist.
        conn.execute('Create table if not exists Student(id integer primary key autoincrement, name text, class text)') #id is the primary key now, sqlite fills it in.

        c = conn.cursor()

        c.execute("PRAGMA table_info(Student)") #check which table we actually opened.
        cols = [row[1] for row in c.fetchall()]
        if cols and cols[0] != 'id': #an old database from the earlier version. 'create if not exists' leaves it alone, so the IDs would come out empty.
            conn.close()
            messagebox.showerror('Database', 'An old Attendance_System.db is in the folder.\nDelete it and classifier.xml, then add the students again.')
            return None

        try:
            c.execute('insert into Student(name, class) values(?, ?)', (
                self.nameTxt.get(),
                self.classTxt.get()
            )) #? instead of f-strings, so an apostrophe in a name cannot break the query.
            conn.commit()
            last_id = c.lastrowid
            print('the ID of the last row inserted is ', last_id)
            return last_id
        finally:
            conn.close() #close it, otherwise the file stays locked.

    def sampleData(self):
        if self.nameTxt.get() == '':
            messagebox.showerror('Missing', 'Please enter the Name')
        elif self.classTxt.get() == '':
            messagebox.showerror('Missing', 'Please enter the Class')
        else:
            id = self.addRecord()
            if id is None: #the old database message already went up.
                return
            count = collect_face_sample.getSampleData(self.nameTxt.get(), id)
            if count == 0:
                messagebox.showerror('Sample Data', 'No face was captured. Check the camera and the light.')
            else:
                messagebox.showinfo('Sample Data', f'Face Sample Collected - {count} images')
