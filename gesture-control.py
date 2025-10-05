import cv2
from cvzone.HandTrackingModule import HandDetector
import pyautogui

# Hand detector
detector = HandDetector(detectionCon=0.5, maxHands=2)

# Camera setup
cap = cv2.VideoCapture(0)
cap.set(3, 600)
cap.set(4, 400)

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)

    hands, img = detector.findHands(img)

    if hands:
        hand = hands[0]  # First detected hand
        if hand['type'] == "Right":  # Check if right hand
            fingers = detector.fingersUp(hand)
            totalFingers = fingers.count(1)

            cv2.putText(img, f'Fingers: {totalFingers}', (50, 50),
                        cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

            # Gesture control
            if totalFingers == 5:
                pyautogui.press('right')
            elif totalFingers == 0:
                pyautogui.press('left')

    cv2.imshow('Camera Feed', img)

    if cv2.waitKey(1) & 0xFF == 27:  # Press ESC to quit
        break

cap.release()
cv2.destroyAllWindows()
