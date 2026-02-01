import tensorflow as tf
import numpy as np
import cv2

# Load trained model
model = tf.keras.models.load_model("model/mnist_cnn_model.h5")

# Load test image
img = cv2.imread("test_digit.png", cv2.IMREAD_GRAYSCALE)

if img is None:
    print("❌ Error: 'test_digit.png' not found! Please assume a file named 'test_digit.png' exists in the root directory for this script to work.")
    exit()

# Resize & normalize
img = cv2.resize(img, (28, 28))
img = img / 255.0

# Reshape
img = img.reshape(1, 28, 28, 1)

# Predict
prediction = model.predict(img)
digit = np.argmax(prediction)

print("🧠 Predicted Digit:", digit)
