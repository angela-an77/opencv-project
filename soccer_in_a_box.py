import cv2 as cv2
from matplotlib import pyplot as plt 
import numpy as np
import finding_objects
from collections import deque

cap = cv2.VideoCapture(0)
frame_cnt = 0
y_goals_initialized = False
p_goals_initialized = False
y_saved_rect = None
p_saved_rect = None

if not cap.isOpened():
    print("Error: Could not open video stream or file")
    exit()

cv2.namedWindow("Soccer in a box")


while True:
    
    # set color bounds (red wraps around in HSV)
    r_lower_bound1 = np.array([0, 220, 120])
    r_upper_bound1 = np.array([3, 260, 260])
    r_lower_bound2 = np.array([177, 220, 120])
    r_upper_bound2 = np.array([180, 260, 260])

    g_lower_bound1 = np.array([40, 130, 100])
    g_upper_bound1 = np.array([60, 210, 260])

    b_lower_bound1 = np.array([90, 130, 110])
    b_upper_bound1 = np.array([110, 230, 250])

    y_lower_bound1 = np.array([17, 180, 75])
    y_upper_bound1 = np.array([19, 240, 165])

    p_lower_bound1 = np.array([130, 100, 60])
    p_upper_bound1 = np.array([170, 150, 95])



    ret, frame = cap.read()
    if not ret: break

    if frame.shape[0] > 0:
        cv2.setMouseCallback("Soccer in a box", finding_objects.identify_hsv, frame)

        height, width, channels = frame.shape
        #print("Height of video cam: {} px      Width of video cam: {} px      Number of channels: {} px".format(height, width, channels))

        if y_goals_initialized is False and p_goals_initialized is False:
            #cv.putText(frame, "hello", (250, 250), cv.FONT_HERSHEY_SIMPLEX, 10, (0, 255, 255), 1)
            y_mask = finding_objects.mask(frame, y_lower_bound1, y_upper_bound1)[0]
            p_mask = finding_objects.mask(frame, p_lower_bound1, p_upper_bound1)[0]

            y_contours = finding_objects.mask_goal(frame, y_mask)
            p_contours = finding_objects.mask_goal(frame, p_mask)

            if y_contours is not None:
                y_boxes = finding_objects.find_goal_box(frame, y_contours)
                y_saved_rect = y_boxes
                y_goals_initialized = True
        

            if p_contours is not None:
                p_boxes = finding_objects.find_goal_box(frame, p_contours)
                p_saved_rect = p_boxes
                p_goals_initialized = True
            
            else:
                y_boxes = y_saved_rect
                p_boxes = p_saved_rect
        if y_saved_rect is not None and p_saved_rect is not None:
            for y_box in y_saved_rect:
                cv2.drawContours(frame, [y_box], 0, (255,255,255), 2)
            for p_box in p_saved_rect:
                cv2.drawContours(frame, [p_box], 0, (255,255,255), 2)
            
    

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

        cv2.imshow("Soccer in a box", frame)
        cv2.waitKey(1)

    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()