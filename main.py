import os
import cv2
from utils.blur_utils import blur_face
from utils.dnn_face_utils import load_dnn_model, detect_faces_dnn

def process_image(image_path, output_path, method="gaussian"):
    proto_path = "models/deploy.prototxt"
    model_path = "models/res10_300x300_ssd_iter_140000.caffemodel"

    image = cv2.imread(image_path)
    if image is None:
        print("Image not found.")
        return

    net = load_dnn_model(proto_path, model_path)
    faces = detect_faces_dnn(image, net)

    print(f"{len(faces)} face(s) detected.")

    for (x, y, w, h) in faces:
        image = blur_face(image, x, y, w, h)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    cv2.imwrite(output_path, image)
    print(f"Saved blurred image to {output_path}")

if __name__ == "__main__":
    input_path = "input/family.jpg"
    output_path = "output/blurred.jpg"
    process_image(input_path, output_path, method="gaussian")
