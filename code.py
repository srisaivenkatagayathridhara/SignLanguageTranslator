import time
import cv2
import pyttsx3

# Initialize pyttsx3 speech engine
engine = pyttsx3.init()

# Function to speak
def speak(message):
    print(f"[Speak] {message}")
    engine.say(message)
    engine.runAndWait()

# Simulated signs and their meanings
demo_signs = [
    ("good_morning", "Namastay!"),
    ("coffee", "I want a cup of coffee"),
    ("super", "Superb work"),
    ("thankyou", "Thank you all"),
    ("on", "Turning on the LED"),   # LED logic removed
    ("off", "Turning off the LED")
]

# Intro
intro_msg = "Hi! I'm your Sign Language Translator. I convert sign to speech."
print(intro_msg)
speak(intro_msg)
time.sleep(2)

# Loop through each simulated sign detection
for i, (sign, message) in enumerate(demo_signs, start=1):
    prompt = "Please show any sign..."
    print(prompt)
    speak(prompt)
    time.sleep(2)

    # Capture a frame from laptop webcam
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    if ret:
        cv2.imshow("Captured Frame", frame)
        cv2.waitKey(1000)  # Wait 1 second to view
        cv2.destroyAllWindows()
    cap.release()

    # Simulated detection
    detected_text = sign.replace('_', ' ').title()
    print(f"Detected Sign: {detected_text}")
    print(f"Message: {message}")
    speak(message)
    time.sleep(2)
