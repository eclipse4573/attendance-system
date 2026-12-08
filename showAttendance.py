from tkinter import *
from tkinter import ttk
import csv
import os
from paths import ATTENDANCE_DIR

class ShowAttendance():
    def __init__(self, master = None):
        att = Toplevel(master)
        att.title("Attendance Records")
        att.geometry('600x500') #yxx.
        att.config(bg = '#333')

        #create notbook widget
        notebook = ttk.Notebook(att)

        path = ATTENDANCE_DIR
        files = []
        if os.path.isdir(path): #listdir on a folder that is not there raises, so check first.
            files = sorted([f for f in os.listdir(path) if f.endswith('.csv')], reverse = True) #csv only, newest date in the first tab.
        print(files)

        if len(files) == 0:
            Label(att, text = 'No attendance records yet.', bg = '#333', fg = 'white').pack(pady = 20)
            return

        colorcode = '#101010'

        for file in files:
            print(file[:-4])
            tab = Frame(notebook, bg = colorcode)
            notebook.add(tab, text = file[:-4])
            c = int(colorcode[1:]) + 1000 #slice to remove the #.
            colorcode = '#' + str(c) #gradients.
            file_path = os.path.join(path, file)
            columns = ["studentID", "studentName", "time"]
            tree = ttk.Treeview(tab, columns = columns, show = 'headings')
            tree.pack(expand = True, fill = "both")
            tree.tag_configure("odd", background = "#505050", foreground = 'white', font = ('poppins', 10, 'italic')) #dark gray. the tag name can be anything.
            tree.tag_configure("even", background = "#202020", foreground = 'white', font = ('poppins', 10, 'italic'))

            with open(file_path, newline = '') as f: #f, not file. the loop variable is already called file.
                csvFile = csv.reader(f)
                # print(csvFile)
                i = 0
                for lines in csvFile:
                    if len(lines) == 0: #csv files end with a blank line, skip it.
                        continue
                    print(lines)
                    #lines is its own collection.
                    if i == 0:
                        for col, title in zip(columns, lines): #the first row of the csv names the columns, so it goes into the real heading bar instead of being a row.
                            tree.heading(col, text = title)
                    elif i % 2 == 0:
                        tree.insert("", "end", values = lines, tags = ('even', )) #tuples cannot contain a single object. they need the comma.
                    else:
                        tree.insert("", "end", values = lines, tags = ('odd', ))
                    i += 1 #outside the if now. it used to go up only once, so every row got the odd tag.

        # tab1 = Frame(notebook, bg='lightblue')
        # notebook.add(tab1, text="TAB1")

        notebook.pack(expand = True, fill = "both") #expand - fill the screen, fill both horizontally and vertically.

        #no mainloop here either, the dashboard already has one.
