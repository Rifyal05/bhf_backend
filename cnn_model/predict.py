import numpy as np
from tensorflow.keras.models import load_model # type: ignore
from tensorflow.keras.preprocessing import image # type: ignore
import os

MODEL_PATH = "model/body/model_obesity_cnn.h5"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model not found at: {MODEL_PATH}")

model = load_model(MODEL_PATH)

def predict_body(image_path):
    img = image.load_img(image_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)

    classes = ['underweight', 'normal', 'overweight', 'obese']
    max_index = np.argmax(prediction)
    
    predicted_class = classes[max_index]
    confidence = float(np.max(prediction))

    return predicted_class, confidence