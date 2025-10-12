import cv2
import argparse
import numpy as np

def identify_hsv(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        pixel_bgr = image[y, x]
        # convert to hsv: needs an image
        pixel_hsv = cv2.cvtColor(pixel_bgr.reshape(1, 1, 3), cv2.COLOR_BGR2HSV)
        print("HSV:", pixel_hsv[0][0])

def mask_ball(image):
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    # red wraps around in HSV
    lower_bound1 = np.array([0, 180, 90])
    upper_bound1 = np.array([5, 240, 250])

    lower_bound2 = np.array([175, 130, 90])
    upper_bound2 = np.array([180, 200, 260])
    
    mask1 = cv2.inRange(hsv, lower_bound1, upper_bound1)
    mask2 = cv2.inRange(hsv, lower_bound2, upper_bound2)
    mask = cv2.bitwise_or(mask1, mask2)
    cv2.imshow("Mask", mask)

    kernel = np.ones((3,3), np.uint8)
    mask = cv2.dilate(mask, kernel, iterations = 5)
    cv2.imshow("Dilated Mask", mask)


    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    ball = cv2.bitwise_and(image, image, mask=mask)
  
    if contours:
        all_points = np.vstack(contours)
        # returns floats
        (x, y), radius = cv2.minEnclosingCircle(all_points)
        center = (int(x), int(y))
        radius = int(radius)
    
    cv2.circle(image, center, radius, (0, 255, 0), 2)
    cv2.circle(image, center, 8, (255, 0, 0), -1)
    return ball


ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
cv2.imshow("Red Ball", image)

#cv2.setMouseCallback("Red Ball", identify_hsv)
cv2.imshow("Red Ball Masked", mask_ball(image))
cv2.imshow("Red Ball Outlined", image)

cv2.waitKey(0)


