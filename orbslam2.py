# ORB SLAM2 Feature Detection & Matching
import cv2
import numpy as np
import time

def capture_two_frames(delay=2):
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open video stream.")
        return None, None

    # Capture the first frame
    ret1, frame1 = cap.read()
    if not ret1:
        print("Error: Could not read frame 1.")
        cap.release()
        return None, None

    # Wait before capturing the second frame
    time.sleep(delay)

    # Capture the second frame
    ret2, frame2 = cap.read()
    if not ret2:
        print("Error: Could not read frame 2.")
        cap.release()
        return None, None

    cap.release()
    return frame1, frame2


def detect_and_match_features(frame1, frame2):
    # Convert frames to grayscale
    gray1 = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)

    # Initialize the ORB detector
    orb = cv2.ORB_create()

    # Detect features and compute descriptors
    kp1, des1 = orb.detectAndCompute(gray1, None)
    kp2, des2 = orb.detectAndCompute(gray2, None)

    # Match descriptors using Brute Force
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = bf.match(des1, des2)
    matches = sorted(matches, key=lambda x: x.distance)

    # Draw top 50 matches
    matched_img = cv2.drawMatches(frame1, kp1, frame2, kp2, matches[:50], None,
                                  flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
    return matched_img


if __name__ == "__main__":
    frame1, frame2 = capture_two_frames(delay=2)
    if frame1 is not None and frame2 is not None:
        matched_img = detect_and_match_features(frame1, frame2)
        cv2.imshow("ORB Feature Matches", matched_img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
