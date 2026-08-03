import cv2
import os

SAVE_PATH = "data/customers"

os.makedirs(SAVE_PATH, exist_ok=True)

def register_customer():

    name = input("Enter Customer Name: ")

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Cannot open webcam")
        return

    print("Press 's' to save customer image")
    print("Press 'q' to quit")

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Customer Registration", frame)

        key = cv2.waitKey(1)

        if key == ord("s"):

            filename = os.path.join(SAVE_PATH, f"{name}.jpg")

            cv2.imwrite(filename, frame)

            print(f"Customer saved: {filename}")

            break

        elif key == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()