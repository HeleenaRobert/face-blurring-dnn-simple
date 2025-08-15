import cv2

def blur_face(image, x, y, w, h, ksize=(51, 51)):
    face = image[y:y+h, x:x+w]
    blurred_face = cv2.GaussianBlur(face, ksize, 0)
    image[y:y+h, x:x+w] = blurred_face
    return image
