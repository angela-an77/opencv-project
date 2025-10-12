import cv2 as cv2
from matplotlib import pyplot as plt 
import numpy as np
import finding_objects
from collections import deque

cap = cv2.VideoCapture(0)

frame_cnt = 0

if not cap.isOpened():
    print("Error: Could not open video stream or file")
    exit()


while True:
    # set color bounds (red wraps around in HSV)
    r_lower_bound1 = np.array([0, 180, 90])
    r_upper_bound1 = np.array([5, 240, 250])
    r_lower_bound2 = np.array([175, 130, 90])
    r_upper_bound2 = np.array([180, 200, 260])

    g_lower_bound1 = np.array([40, 130, 130])
    g_upper_bound1 = np.array([60, 210, 230])

    b_lower_bound1 = np.array([90, 130, 120])
    b_upper_bound1 = np.array([120, 230, 250])


    ret, frame = cap.read()
    if not ret: break

    if frame.shape[0] > 0:
        height, width, channels = frame.shape
        #print("Height of video cam: {} px      Width of video cam: {} px      Number of channels: {} px".format(height, width, channels))

        #cv.putText(frame, "hello", (250, 250), cv.FONT_HERSHEY_SIMPLEX, 10, (0, 255, 255), 1)

        ball_mask = finding_objects.mask(frame, r_lower_bound1, r_upper_bound1, r_lower_bound2, r_upper_bound2)[0]
        g_mask = finding_objects.mask(frame, g_lower_bound1, g_upper_bound1)[0]
        b_mask = finding_objects.mask(frame, b_lower_bound1, b_upper_bound1)[0]
    
        ball_center, ball_radius = finding_objects.find_outline(frame, ball_mask)
        g_center, g_radius = finding_objects.find_outline(frame, g_mask)
        b_center, b_radius = finding_objects.find_outline(frame, b_mask)
        dims = [[ball_center, ball_radius], [g_center, g_radius], [b_center, b_radius]]

        for i in range(len(dims)):
            finding_objects.annotate_circle(frame, dims[i][0], dims[i][1])
    
        if not any(dim[0] == (0, 0) for dim in dims):
            cv2.line(frame, ball_center, g_center, (0,0,0), 2)
            cv2.line(frame, ball_center, b_center, (0,0,0), 2)

        cv2.imshow("Live Video Feed", frame)
        cv2.waitKey(1)

    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()