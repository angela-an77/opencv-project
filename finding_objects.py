import cv2
import argparse
import numpy as np

# used to determine color bounds and goalpost coordinates
def hsv_and_coord(event, x, y, flags, frame):
    if event == cv2.EVENT_LBUTTONDOWN:
        pixel_bgr = frame[y, x]
        # convert to hsv: needs an image
        pixel_hsv = cv2.cvtColor(pixel_bgr.reshape(1, 1, 3), cv2.COLOR_BGR2HSV)
        print("HSV:", pixel_hsv[0][0],  "Pixel Coordinates: (",x,", ",y,")")
        

# masking colored objects
def mask(image, lower_bound1, upper_bound1, lower_bound2=None, upper_bound2=None):
    blurred = cv2.GaussianBlur(image, (7,7), 0)
    # hsv is less temperamental than bgr in differnt lighting
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
     
    mask1 = cv2.inRange(hsv, lower_bound1, upper_bound1)
    #cv2.imshow("Mask", mask)

    if lower_bound2 is None:
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3,3))
        mask = cv2.morphologyEx(mask1, cv2.MORPH_CLOSE, kernel, iterations = 7)
        mask = cv2.morphologyEx(mask1, cv2.MORPH_OPEN, kernel, iterations = 1)
        mask = cv2.dilate(mask1, kernel, iterations = 1)

    # for colors that wrap around both ends of spectrum (red)
    else:
        mask2 = cv2.inRange(hsv, lower_bound2, upper_bound2)
        combined_mask = cv2.bitwise_or(mask1, mask2)
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5,5))
        mask = cv2.morphologyEx(combined_mask, cv2.MORPH_CLOSE, kernel, iterations = 3)
        mask = cv2.morphologyEx(combined_mask, cv2.MORPH_OPEN, kernel, iterations = 1)
        mask = cv2.dilate(combined_mask, kernel, iterations = 1)

    masked_object = cv2.bitwise_and(image, image, mask=mask)

    return mask, masked_object, hsv

    #cv2.imshow("Dilated Mask", mask)

# find center and radius of ball and corners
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

# draw center and circle of ball and corners
def annotate_circle(image, center, radius):
    if center is not None:
        cv2.circle(image, center, radius, (0,0,0), 4)
        cv2.circle(image, center, 4, (0,0,0), -1)

# find contours of goalposts
def mask_goal(image, mask):
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if contours:
        contours = [contour for contour in contours if cv2.contourArea(contour) >= 50]
        two_largest = sorted(contours, key=cv2.contourArea, reverse=True)[:2]
    else:
        two_largest = None

    return two_largest

# find four corners of each goalpost
def find_goal_box(image, contours):
    boxes = []
    for contour in contours:
        rect = cv2.minAreaRect(contour)
        box = cv2.boxPoints(rect)
        box = np.round(box).astype(int)
        boxes.append(box)
    return boxes


"""
ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
cv2.imshow("Colors", image)

cv2.setMouseCallback("Colors", identify_hsv)

cv2.waitKey(0)

no_bright = mask(image, np.array([17, 100, 100]), np.array([30, 255, 280]))[2]
brightened_image = mask(image, np.array([17, 100, 100]), np.array([30, 255, 280]))[3]

cv2.imshow("No bright", cv2.cvtColor(no_bright, cv2.COLOR_HSV2BGR))
cv2.imshow("Bright", cv2.cvtColor(brightened_image, cv2.COLOR_HSV2BGR))

cv2.waitKey(0)

cv2.imshow("Red Ball Masked", mask(image)[1])

find_ball(image, mask_ball(image)[0])
cv2.imshow("Red Ball Outlined", image)
"""




