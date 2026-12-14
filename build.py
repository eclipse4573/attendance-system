import os
import sys
import subprocess

#builds a single file app with pyinstaller. run it on the operating system you want the build for,
#a windows exe can only be built on windows.
#   pip install pyinstaller
#   python build.py

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sep = os.pathsep #';' on windows, ':' on mac and linux. pyinstaller wants the one for this os.

icons = os.path.join(BASE_DIR, 'app_images')
cascade = os.path.join(BASE_DIR, 'haarcascade_frontalface_default.xml')

if not os.path.isdir(icons):
    print('app_images folder is missing. the buttons need it.')
    sys.exit(1)

if not os.path.exists(cascade):
    print('haarcascade_frontalface_default.xml is missing. face detection needs it.')
    sys.exit(1)

command = [
    sys.executable, '-m', 'PyInstaller',
    '--noconfirm', '--clean',
    '--onefile', #one single file instead of a folder.
    '--windowed', #no black console window behind the app.
    '--name', 'AttendanceSystem',
    '--add-data', icons + sep + 'app_images', #bundle the icons.
    '--add-data', cascade + sep + '.', #bundle the cascade next to them.
    os.path.join(BASE_DIR, 'app.py')
]

print(' '.join(command))
subprocess.run(command, check = True)

print()
print('done. the app is in the dist folder.')
print('the database, student_images and attendance are created next to the app when it runs.')
