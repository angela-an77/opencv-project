# Options to translate side perspective to bird's eye view:
#   1. Use Image Transformations (Chapter 6) to try and morph the image into
#      what it looks like from the top
#   2. Just take it at face value: Find number of pixels the line is and what it
#      is in real life and scale it up by that factor, and then tweak later
#      (might not work)

# Box:
#   Dimensions of box (in): 22.5 x 19 -- * multiply by 100 * --> Dimensions of box (px): 2250 x 1900 
#   In pixels: coord 1: (400, 700), coord 2: (400, 1150), coord 3: (1950, 700), coord 4: (1950, 1150)
# 

import cv2
import numpy as np
import argparse

# coords must be lists with x and y coordinates

# side
sfar_yellow = [160, 776]
snear_yellow = [453, 702]
sfar_purple = [1548, 708]
snear_purple = [1845, 777]
sgreen_corner = [426, 620]
sblue_corner = [1498, 627]

# top
tfar_yellow = [400, 700]
tnear_yellow = [400, 1150]
tfar_purple = [1950.700]
tnear_purple = [1950, 1150]
tgreen_corner = [0, 0]
tblue_corner = [2250, 0]


def side_to_top(frame, coord1, coord2, coord3, coord4):
    frame_points = np.float32((coord1, coord2, coord3, coord4))
    cv2.imshow("Side View", frame)

    box_width = 2250
    box_height = 1900
    destination_points = np.float32([tfar_yellow, tnear_yellow, tfar_purple, tnear_purple])

    M = cv2.getPerspectiveTransform(frame_points, destination_points)
    top_view_frame = cv2.warpPerspective(image, M, [box_width, box_height])
    cv2.imshow("Top View", top_view_frame)
    cv2.waitKey(0)
    


ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required = True, help = "Path to to the image")
args = vars(ap.parse_args())

image = cv2.imread(args["image"])

side_to_top(image, sfar_yellow, snear_yellow, sfar_purple, snear_purple)

cv2.destroyAllWindows()
