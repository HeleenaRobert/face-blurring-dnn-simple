# 🖼️ Face Blurring with OpenCV DNN - Simple Version

![Banner](banner.png)

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-blueviolet?logo=opencv)](https://opencv.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Made by Heleena Robert](https://img.shields.io/badge/Made%20by-Heleena%20Robert-8A2BE2?style=flat-square)](https://github.com/HeleenaRobert)

A lightweight face blurring tool using OpenCV's deep learning-based face detector (ResNet SSD).  
Applies a basic rectangular Gaussian blur to detected faces — minimal, fast, and beginner-friendly.

---

## 📜 Description

This version uses OpenCV DNN with a ResNet SSD model to detect faces in images or videos, and applies a simple **Gaussian blur** for anonymization.

Ideal for quick privacy filtering without complex configurations.

---

## 🚀 Features

- DNN-based face detection (ResNet SSD)
- Rectangular Gaussian blur
- Lightweight and easy to use
- Works on images and videos

---

## 🛠️ Technologies Used

- Python 3
- OpenCV
- NumPy
- Pretrained ResNet SSD Face Detector (Caffe format)

---

## 📁 Project Structure

```plaintext
face-blurring-dnn-simple/
│ 
├── models/
│   ├── deploy.prototxt
│   └── res10_300x300_ssd_iter_140000.caffemodel
│ 
├── input/
│   ├── family.jpg
│   └── boy.jpg
│ 
├── output/
│   └── blurred.jpg
│ 
├── utils/
│   ├── blur_utils.py
│   └── dnn_face_utils.py
│ 
├── main.py
│ 
├── requirements.txt
├── .gitignore
├── LICENSE
├── banner.png
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/HeleenaRobert/face-blurring-dnn-simple.git
cd face-blurring-dnn-simple
```

### 2️⃣ Create a Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 📥 DNN Model Files

Download and place the following in the **`models/`** folder:

- `deploy.prototxt`  
  <https://raw.githubusercontent.com/opencv/opencv/master/samples/dnn/face_detector/deploy.prototxt>

- `res10_300x300_ssd_iter_140000.caffemodel`  
  <https://github.com/opencv/opencv_3rdparty/raw/dnn_samples_face_detector_20170830/res10_300x300_ssd_iter_140000.caffemodel>

📌 Note: The required model files are already included in this repository under the models/ folder, so downloading is optional.

---

## ▶️ Usage

1. Place your input image/video in the **`input/`** folder.  
2. Run:

   ```bash
   python main.py
   ```

3. Blurred output will be saved in the **`output/`** folder.

---

## 🖼️ Output Sample

![Sample Output](output/blurred.jpg)

---

## 📝 License

This project is licensed under the [MIT License](LICENSE).

---

## 👩‍💻 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)
