import cv2
import argparse

def find_hsv(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        pixel_bgr = image[y, x]
        # convert to hsv: needs an image
        pixel_hsv = cv2.cvtColor(pixel_bgr.reshape(1, 1, 3), cv2.COLOR_BGR2HSV)
        print("BGR:", pixel_bgr, " --> HSV:", pixel_hsv[0][0])

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
cv2.imshow("Red Ball", image)

cv2.setMouseCallback("Red Ball", find_hsv)

cv2.waitKey(0)


