import cv2
from cvzone.HandTrackingModule import HandDetector

def recognize_gesture():
    cap = cv2.VideoCapture(0)
    detector = HandDetector(detectionCon=0.7, maxHands=1)

    while True:
        success, frame = cap.read()
        if not success:
            continue

        hands, frame = detector.findHands(frame)

        if hands:
            hand = hands[0]
            fingers = detector.fingersUp(hand)

            # Gesture mapping
            if fingers == [0,1,0,0,0]:
                gesture = "ONE"
            elif fingers == [0,1,1,0,0]:
                gesture = "TWO"
            elif fingers == [1,1,1,1,1]:
                gesture = "HELLO"
            else:
                gesture = "UNKNOWN"

            cv2.putText(frame, f"Gesture: {gesture}",
                        (30, 50), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0,255,0), 2)

            cap.release()
            cv2.destroyAllWindows()
            return gesture

        cv2.imshow("Gesture Recognition", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
    return None
