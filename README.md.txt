# Hand Gesture Controlled Virtual Drawing Application

This project is a real-time computer vision application that allows users to draw on the screen using hand gestures captured through a webcam. It uses MediaPipe for hand landmark detection and OpenCV for video processing and drawing. The goal of this project is to demonstrate practical usage of computer vision, gesture recognition, and real-time interaction.

---

PROJECT OVERVIEW  
The application tracks the user’s hand using a webcam. Based on predefined hand gestures, the system allows the user to draw, move, or clear the drawing canvas. Drawing happens in real time by tracking the index finger position and rendering lines on a persistent canvas.

---

FEATURES  
• Real-time hand detection  
• Index finger–based air drawing  
• Gesture-based draw and move modes  
• Clear canvas using closed fist gesture  
• Keyboard-based color control  
• Keyboard-based brush thickness control  
• Persistent drawing canvas for smooth drawing  
• Stable and flicker-free interaction  

---

TECHNOLOGIES USED  
• Python 3.11  
• OpenCV  
• MediaPipe  
• NumPy  

---

HOW IT WORKS  
MediaPipe provides 21 hand landmark points for each detected hand.  
The index finger tip landmark is tracked continuously.  
Gesture logic is applied to determine whether the user is drawing, moving, or clearing the canvas.  
Drawing is done on a separate canvas, which is blended with the live camera feed for smooth visualization.

---

GESTURE CONTROLS  
• Index finger up → Draw  
• Index + middle finger up → Move (no drawing)  
• Closed fist → Clear canvas  

---

KEYBOARD CONTROLS  
• r → Red color  
• g → Green color  
• b → Blue color  
• + → Increase brush thickness  
• - → Decrease brush thickness  
• q → Quit application  

---

INSTALLATION & EXECUTION  

1. Clone the repository  
git clone https://github.com/2400030303/HAND_GESTURE_VIRTUAL_DRAWING.git  

2. Navigate to the project folder  
cd Hand-Gesture-Virtual-Drawing  

3. Install required dependencies  
pip install -r requirements.txt  

4. (Optional) Start OBS Virtual Camera if OpenCV cannot access the webcam  

5. Run the application  
python final_hand_gesture_drawing.py  

---

NOTES  
• MediaPipe uses pre-trained hand landmark models.  
• No machine learning model training is required.  
• The project focuses on computer vision and gesture logic rather than model training.  
• OBS Virtual Camera can be used if the system webcam is not accessible directly.  

---

AUTHOR  
Y. PAVAN SAI SANTHOSH  
B.TECH CSE Student  
CODER||DEVELOPER||TECH ENTHUSIAST
