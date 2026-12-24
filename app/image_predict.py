
import cv2
from keras.models import load_model
from keras.applications.resnet50 import preprocess_input
import numpy as np
import io

beauty_model = load_model('models/facial_model.keras')
face_model = cv2.CascadeClassifier('models/haarcascade_frontalface_alt2.xml')
age_model = load_model('models/age_model.keras')

beauty_map = {0:'Unattractive 😶' , 1:'Plain 😐' , 2: 'Good 🙂' , 3:'Hot 🔥' , 4: 'Goddess 👑'}

def image_read(downloaded_file):
    image_bytes = io.BytesIO(downloaded_file)
    np_arr = np.frombuffer(image_bytes.getvalue(), np.uint8)
    image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    gray = cv2.cvtColor(image , cv2.COLOR_BGR2GRAY)
    faces = face_model.detectMultiScale(gray , 1.1 , 5 , minSize= (30,30))
    if len(faces) > 1:
        raise ValueError('more than one face founded')
    if len(faces) == 0:
        raise ValueError('no face founded')
    face = faces[0] 
    image_face = image[face[1]:face[1] + face[3] , face[0]:face[0] + face[2]] 
    p1 = (face[0] , face[1])
    p2 = (face[0] + face[2] , face[1] + face[3])
    cv2.rectangle(image , p1,p2 , (4,230 , 10) , 2)
    p_image = cv2.resize(image_face , (100 , 100))
    p_image = np.array([p_image])
    p_image = preprocess_input(p_image)
    return image , p_image


def image_out_put(image):
    if image.ndim == 4:
        image = image[0]
    image_to_encode = image.astype(np.uint8)
    success, buffer = cv2.imencode('.jpg', image_to_encode)
    if not success:
        raise ValueError("error in encoding")
    out_image_bytes = io.BytesIO(buffer.tobytes())
    out_image_bytes.seek(0)
    return out_image_bytes

def predict(image):
    beauty = beauty_model.predict(image)
    beauty = np.argmax(beauty)
    beauty = beauty_map[beauty]
    age = age_model.predict(image).reshape(-1)
    age = int(age[0])
    return beauty , age
    