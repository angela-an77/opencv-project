import cv2
import argparse
import numpy as np

def identify_hsv(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        pixel_bgr = image[y, x]
        # convert to hsv: needs an image
        pixel_hsv = cv2.cvtColor(pixel_bgr.reshape(1, 1, 3), cv2.COLOR_BGR2HSV)
        print("HSV:", pixel_hsv[0][0])

def mask(image, lower_bound1, upper_bound1, lower_bound2=None, upper_bound2=None):
    blurred = cv2.GaussianBlur(image, (7,7), 0)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    
    mask1 = cv2.inRange(hsv, lower_bound1, upper_bound1)
    #cv2.imshow("Mask", mask)

    if lower_bound2 is None:
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3,3))
        mask = cv2.morphologyEx(mask1, cv2.MORPH_CLOSE, kernel, iterations = 7)
        mask = cv2.morphologyEx(mask1, cv2.MORPH_OPEN, kernel, iterations = 1)
        mask = cv2.dilate(mask1, kernel, iterations = 1)

    else:
        mask2 = cv2.inRange(hsv, lower_bound2, upper_bound2)
        combined_mask = cv2.bitwise_or(mask1, mask2)
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5,5))
        mask = cv2.morphologyEx(combined_mask, cv2.MORPH_CLOSE, kernel, iterations = 3)
        mask = cv2.morphologyEx(combined_mask, cv2.MORPH_OPEN, kernel, iterations = 1)
        mask = cv2.dilate(combined_mask, kernel, iterations = 1)

    masked_object = cv2.bitwise_and(image, image, mask=mask)

    return mask, masked_object

    #cv2.imshow("Dilated Mask", mask)


def find_outline(image, mask):
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    center = (0, 0)
    radius = 0
    if contours:
        all_points = np.vstack(contours)
        # returns floats
        (x, y), radius = cv2.minEnclosingCircle(all_points)
        # takes ints
        center = (int(x), int(y))
        radius = int(radius)

    return center, radius

def annotate_circle(image, center, radius):
    if center is not None:
        cv2.circle(image, center, radius, (0,0,0), 4)
        cv2.circle(image, center, 6, (0,0,0), -1)

"""
ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
cv2.imshow("Field", image)

cv2.setMouseCallback("Field", identify_hsv)

cv2.waitKey(0)

cv2.imshow("Red Ball Mask", mask(image)[0])
cv2.imshow("Red Ball Masked", mask(image)[1])

find_ball(image, mask_ball(image)[0])
cv2.imshow("Red Ball Outlined", image)

"""




