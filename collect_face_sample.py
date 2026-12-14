import cv2 as cv
import os
from paths import STUDENT_IMAGES, cascade_path

def getSampleData(name, id):
    print(name, id)
    filepath = os.path.join(STUDENT_IMAGES, str(name) + "_" + str(id))
    os.makedirs(filepath, exist_ok = True) #exist_ok, so a second student with the same name does not crash the app. mkdir did.

    faceCascade = cv.CascadeClassifier(cascade_path())
    if faceCascade.empty(): #an empty cascade detects nothing and says nothing, so check it here.
        print('haarcascade_frontalface_default.xml could not be loaded.')
        return 0

    capture = cv.VideoCapture(0)
    if not capture.isOpened():
        print('camera could not be opened.')
        return 0

    image_id = 0
    frame_count = 0

    while True:
        ret, my_frame = capture.read() #ret - retained.
        if not ret:
            print('could not read from the camera.')
            break

        frame_count += 1
        face = cv.cvtColor(my_frame, cv.COLOR_BGR2GRAY)
        features = faceCascade.detectMultiScale(face, 1.2, 5) #image, scalefactor, neighbor.

        for (x, y, w, h) in features:
            cv.rectangle(my_frame, (x, y), (x+w, y+h), (0, 255, 0), 2) #just to show where the face was found.

        if frame_count % 5 == 0 and len(features) > 0: #every 5th frame, otherwise the 100 samples are 100 copies of the same second.
            (x, y, w, h) = features[0]
            sample = face[y:y+h, x:x+w] #save the cropped face only. recognition also works on a crop, so the training data has to match.
            sample = cv.resize(sample, (200, 200)) #one size for every sample.
            image_id += 1
            finalpath = os.path.join(filepath, str(name) + '-' + str(id) + '-' + str(image_id) + '.png')
            cv.imwrite(finalpath, sample)

        cv.putText(my_frame, f'Samples: {image_id}/100', (10, 30), cv.FONT_HERSHEY_COMPLEX, 0.7, (0, 255, 0), 2) #f - format.
        cv.imshow(str(name), my_frame)

        if cv.waitKey(1) == 13 or image_id == 100: #13 is enter.
            break

    capture.release()
    cv.destroyAllWindows()
    print('samples saved >>>>>', image_id)
    return image_id #add_student uses this to tell you how many were taken.
