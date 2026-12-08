# Face Recognition Attendance System

A desktop attendance app in Python. It registers a student with a webcam, trains a face
recognition model on the captured samples, and then marks attendance into a CSV file per day by
recognising faces from the camera.

Built with Tkinter for the interface and OpenCV's LBPH face recogniser.

## Demo

![Demo](docs/demo.gif)

## How it works

1. **Add Student** — enter a name and class. The student gets an ID from the database, and the
   webcam captures up to 100 cropped face samples into `student_images/Name_ID/`.
2. **Train System** — every sample is loaded, labelled with its student ID, and used to train an
   LBPH recogniser. The model is saved as `classifier.xml`.
3. **Mark Attendance** — the camera looks for faces, each detected face is matched against the
   trained model, and a recognised student is written once into `attendance/YYYY-MM-DD.csv`.
4. **Gallery** / **Show Attendance** — browse the registered students, and read each day's
   attendance in its own tab.

## Run it from source

Python 3.9 or newer, and a webcam.

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
pip install -r requirements.txt
python app.py
```

`cv2.face` is only in the contrib build of OpenCV, so install `opencv-contrib-python` and not
plain `opencv-python`. Both install into the same `cv2` folder and overwrite each other.

Press **Enter** to close any camera window.

## Build a standalone app

No Python needed on the machine that runs it.

```bash
pip install pyinstaller
python build.py
```

The app lands in `dist/`. PyInstaller builds only for the operating system you run it on, so a
Windows `.exe` has to be built on Windows. The database, the student images and the attendance
files are created next to the app, not inside it, so they survive a restart.

## Project structure

```
app.py                  the dashboard, every button lives here
paths.py                where the app reads from and writes to
add_student.py          the student form, writes to the database
collect_face_sample.py  captures cropped face samples from the webcam
trainData.py            trains the LBPH recogniser
markattendance.py       recognises faces and writes the daily csv
showGallery.py          thumbnails of the registered students
showAttendance.py       one tab per day of attendance records
```

Created at runtime and deliberately not in this repo: `Attendance_System.db`, `classifier.xml`,
`student_images/`, `attendance/`.

## Limitations

This is a learning project, not something to run a real school on.

- LBPH is sensitive to lighting and angle. Samples captured in one room may not match a face seen
  in another, and the confidence threshold in `markattendance.py` needs tuning for your setup.
- Haar cascade face detection misses faces that are turned away from the camera.
- A photograph held up to the camera can be recognised. There is no liveness check.
- One camera window at a time, and attendance is marked once per student per day.

## A note on face data

Face images are biometric data. Nothing in this repo contains anyone's face: the database, the
trained model and the captured images are all gitignored, and so are the ones you create. Collect
samples only from people who have agreed to it, and get a parent's consent for anyone under 18.

## Credits

`haarcascade_frontalface_default.xml` is the frontal face detector from the
[OpenCV](https://github.com/opencv/opencv) project, used under the BSD licence. It ships with this
repo because OpenCV 5 no longer includes the cascade files in its Python package.

## License

MIT, see [LICENSE](LICENSE).
