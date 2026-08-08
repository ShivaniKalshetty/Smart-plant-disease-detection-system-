from flask import Flask
from flask import render_template
from flask import request
from flask import jsonify

import tensorflow as tf
import numpy as np
from PIL import Image
from datetime import datetime

app = Flask(__name__)

# Load trained model
model = tf.keras.models.load_model(
    "model/plant_disease_model.h5"
)

# Disease Classes
class_names = [
    "Pepper Healthy",
    "Potato Early Blight",
    "Potato Late Blight",
    "Tomato Early Blight",
    "Tomato Healthy",
    "Tomato Late Blight"
]

# Intelligent Disease Information
disease_info = {

    "Pepper Healthy": {

        "plant":
        "Pepper",

        "status":
        "Healthy ✅",

        "severity":
        "None",

        "description":
        "The plant leaf appears healthy and free from disease symptoms.",

        "observation":
        "No abnormal spots or fungal infection detected.",

        "treatment":
        "No treatment required.",

        "prevention":
        "Maintain regular watering and sunlight.",

        "fertilizer":
        "Organic compost",

        "recovery":
        "Healthy condition maintained"
    },

    "Potato Early Blight": {

        "plant":
        "Potato",

        "status":
        "Needs Attention ⚠",

        "severity":
        "Moderate",

        "description":
        "Early blight is a fungal disease causing dark spots and leaf yellowing.",

        "observation":
        "Circular dark lesions identified on leaf surface.",

        "treatment":
        "Apply copper fungicide and remove infected leaves.",

        "prevention":
        "Avoid overwatering and improve airflow.",

        "fertilizer":
        "Nitrogen-rich fertilizer",

        "recovery":
        "7–14 days"
    },

    "Potato Late Blight": {

        "plant":
        "Potato",

        "status":
        "Critical ⚠",

        "severity":
        "Severe",

        "description":
        "Late blight is a rapidly spreading fungal disease.",

        "observation":
        "Large black lesions and decayed areas detected.",

        "treatment":
        "Immediate fungicide spray recommended.",

        "prevention":
        "Reduce humidity and avoid wet leaves.",

        "fertilizer":
        "Potassium-rich fertilizer",

        "recovery":
        "10–20 days"
    },

    "Tomato Early Blight": {

        "plant":
        "Tomato",

        "status":
        "Needs Attention ⚠",

        "severity":
        "Moderate",

        "description":
        "A fungal infection causing dark brown circular spots on leaves.",

        "observation":
        "Brown lesions indicate fungal disease symptoms.",

        "treatment":
        "Use copper fungicide and remove damaged leaves.",

        "prevention":
        "Avoid standing water on leaves.",

        "fertilizer":
        "Organic manure",

        "recovery":
        "7–14 days"
    },

    "Tomato Healthy": {

        "plant":
        "Tomato",

        "status":
        "Healthy ✅",

        "severity":
        "None",

        "description":
        "Leaf appears healthy and disease-free.",

        "observation":
        "No disease symptoms detected.",

        "treatment":
        "No treatment needed.",

        "prevention":
        "Continue proper care and monitoring.",

        "fertilizer":
        "Balanced NPK fertilizer",

        "recovery":
        "Healthy condition maintained"
    },

    "Tomato Late Blight": {

        "plant":
        "Tomato",

        "status":
        "Critical ⚠",

        "severity":
        "Severe",

        "description":
        "A severe fungal disease affecting tomato leaves.",

        "observation":
        "Dark lesions and rapid infection spread detected.",

        "treatment":
        "Immediate fungicide treatment required.",

        "prevention":
        "Avoid humid environment and overwatering.",

        "fertilizer":
        "Potassium supplement",

        "recovery":
        "10–20 days"
    }
}


@app.route("/")
def home():

    return render_template(
        "index.html"
    )


@app.route(
    "/predict",
    methods=["POST"]
)
def predict():

    try:

        file = request.files[
            "file"
        ]

        # Open image
        image = Image.open(
            file
        ).convert("RGB")

        # Resize image
        image = image.resize(
            (128, 128)
        )

        # Convert image
        image = np.array(
            image
        ) / 255.0

        image = np.expand_dims(
            image,
            axis=0
        )

        # Prediction
        prediction = model.predict(
            image
        )

        predicted_class = np.argmax(
            prediction
        )

        confidence = round(
            float(
                np.max(
                    prediction
                ) * 100
            ),
            2
        )

        disease = class_names[
            predicted_class
        ]

        info = disease_info[
            disease
        ]

        current_time = datetime.now(
        ).strftime(
            "%d %B %Y | %I:%M %p"
        )

        return jsonify({

            "plant":
            info["plant"],

            "prediction":
            disease,

            "confidence":
            confidence,

            "status":
            info["status"],

            "severity":
            info["severity"],

            "description":
            info["description"],

            "observation":
            info["observation"],

            "treatment":
            info["treatment"],

            "prevention":
            info["prevention"],

            "fertilizer":
            info["fertilizer"],

            "recovery":
            info["recovery"],

            "time":
            current_time
        })

    except Exception as e:

        return jsonify({
            "error":
            str(e)
        })


if __name__ == "__main__":

    app.run(
        debug=True
    )