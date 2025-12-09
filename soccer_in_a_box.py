import cv2 as cv2
from matplotlib import pyplot as plt 
import numpy as np
import finding_objects
from collections import deque
import time

# get feed from phone
cap = cv2.VideoCapture(0)
start_time = time.time()

# check if camera has found goals yet
y_goals_initialized = False
p_goals_initialized = False
# each goal's position will not change during game
y_saved_rects = None
p_saved_rects = None
# x value of midpoint of each goal
yx_midpoint = None
px_midpoint = None

# number of goals the yellow/purple TEAM has score (not how many went in THAT goal)
y_goals = 0
p_goals = 0

playing_status = True
display_message = False


if not cap.isOpened():
    print("Error: Could not open video stream or file")
    exit()

cv2.namedWindow("Soccer in a Box")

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
    
    # at school
    y_lower_bound1 = np.array([14, 150, 75])
    y_upper_bound1 = np.array([19, 250, 240])
    
    # at home
    # y_lower_bound1 = np.array([19, 100, 75])
    # y_upper_bound1 = np.array([20, 250, 250])
    
    p_lower_bound1 = np.array([130, 100, 60])
    p_upper_bound1 = np.array([170, 200, 170])


    ret, frame = cap.read()
    if not ret: break

    if frame.shape[0] > 0:

        # toggle playing or not playing
        def status_clicked(event, x, y, flags, frame):
            global playing_status
            if event == cv2.EVENT_LBUTTONDOWN:
                print("clicked", x, y)
                if 1600 < x < 1905 and 10 < y < 100:
                    #print("should switch")
                    playing_status = not playing_status
                    #print(playing_status)
                    
        cv2.setMouseCallback("Soccer in a box", status_clicked, frame)

        # COMMENT OUT WHEN READY TO RUN
        # cv2.setMouseCallback("Soccer in a box", finding_objects.hsv_and_coord, frame)
        
        # track goals only if status allows
        if playing_status == True:
            cv2.rectangle(frame, (1600, 10), (1905, 100), (0,255,0), -1)
            cv2.putText(frame, "PLAYING...", (1620, 70), cv2.FONT_HERSHEY_TRIPLEX, 1.5, (0, 0, 0), 2)
        else:
            cv2.rectangle(frame, (1600, 10), (1905, 100), (0,255,255), -1)
            cv2.putText(frame, "PLAY AGAIN?", (1620, 70), cv2.FONT_HERSHEY_TRIPLEX, 1.25, (0, 0, 0), 2)
        

        # scoreboard
        cv2.rectangle(frame, (585, 45), (1365, 430), (51,51,51), -1)
        cv2.putText(frame, "S C O R E B O A R D", (805, 92), cv2.FONT_HERSHEY_TRIPLEX, 1, (255, 255, 255), 2)

        cv2.rectangle(frame, (605, 125), (865, 355), (0,0,0), -1)
        cv2.putText(frame, "TEAM YELLOW", (622, 400), cv2.FONT_HERSHEY_TRIPLEX, 1, (30, 200, 226), 2)
        cv2.putText(frame, f"{y_goals:02d}", (610, 307), cv2.FONT_HERSHEY_TRIPLEX, 6.25, (255, 255, 255), 2)
        

        cv2.rectangle(frame, (1085, 125), (1345, 355), (0,0,0), -1)
        cv2.putText(frame, "TEAM PURPLE", (1098, 400), cv2.FONT_HERSHEY_TRIPLEX, 1, (222, 3, 173), 2)
        cv2.putText(frame, f"{p_goals:02d}", (1090, 307), cv2.FONT_HERSHEY_TRIPLEX, 6.25, (255, 255, 255), 2)

        cv2.circle(frame, (977,240), 90, (71,71,71), -1)
        cv2.putText(frame, "TIME", (950, 370), cv2.FONT_HERSHEY_TRIPLEX, 0.75, (255, 255, 255), 1)


        # countdown
        elapsed_time = int(time.time() - start_time)
        if elapsed_time == 0:
            cv2.rectangle(frame, (0, 0), (1920, 1080), (0,0,0), -1)
            cv2.putText(frame, "3", (860,590), cv2.FONT_HERSHEY_TRIPLEX, 10, (0, 0, 255), 10)
            cv2.waitKey(1)
        elif elapsed_time == 1:
            cv2.rectangle(frame, (0, 0), (1920, 1080), (0,0,0), -1)
            cv2.putText(frame, "2", (860,590), cv2.FONT_HERSHEY_TRIPLEX, 10, (0, 0, 255), 10)
            cv2.waitKey(1)
        elif elapsed_time == 2:
            cv2.rectangle(frame, (0, 0), (1920, 1080), (0,0,0), -1)
            cv2.putText(frame, "1", (860,590), cv2.FONT_HERSHEY_TRIPLEX, 10, (0, 0, 255), 10)
            cv2.waitKey(1)
        elif elapsed_time == 3: 
            cv2.rectangle(frame, (0, 0), (1920, 1080), (0,0,0), -1)
            cv2.putText(frame, "GO!", (700,600), cv2.FONT_HERSHEY_TRIPLEX, 10, (0, 255, 0), 10)
            cv2.waitKey(1)
        else:
            gametime = elapsed_time - 4
            minutes = gametime // 60
            seconds = gametime % 60
            cv2.putText(frame, f"{minutes:02d}:{seconds:02d}", (910, 260), cv2.FONT_HERSHEY_TRIPLEX, 1.5, (255, 255, 255), 2)
            cv2.waitKey(1)
    

        height, width, channels = frame.shape
        #print("Height of video cam: {} px      Width of video cam: {} px      Number of channels: {} px".format(height, width, channels))

        # find goals
        if y_goals_initialized is False and p_goals_initialized is False:
            y_mask = finding_objects.mask(frame, y_lower_bound1, y_upper_bound1)[0]
            p_mask = finding_objects.mask(frame, p_lower_bound1, p_upper_bound1)[0]

            y_contours = finding_objects.mask_goal(frame, y_mask)
            p_contours = finding_objects.mask_goal(frame, p_mask)

            # save position of found goals
            if y_contours is not None:
                y_boxes = finding_objects.find_goal_box(frame, y_contours)
                y_saved_rects = y_boxes
                y_goals_initialized = True

            if p_contours is not None:
                p_boxes = finding_objects.find_goal_box(frame, p_contours)
                p_saved_rects = p_boxes
                p_goals_initialized = True
            
            # don't change once position of goals are established
            else:
                y_boxes = y_saved_rects
                p_boxes = p_saved_rects

        # draw a separate rectangle around each goal post
        if y_saved_rects is not None and p_saved_rects is not None:
            for y_box in y_saved_rects:
                cv2.drawContours(frame, [y_box], 0, (255,255,255), 2)
            for p_box in p_saved_rects:
                cv2.drawContours(frame, [p_box], 0, (255,255,255), 2)
            
            # yellow goal
            if len(y_saved_rects) == 2:
                # only looking at back goal
                if cv2.contourArea(y_saved_rects[0]) > cv2.contourArea(y_saved_rects[1]):
                    yback_goal_post = y_saved_rects[0]
                else:
                    yback_goal_post = y_saved_rects[1]
                
                # find x-coordinate of left and right bounds of [tilted] rectangle
                yavg_x_left = (yback_goal_post[0][0] + yback_goal_post[1][0])/2
                yavg_x_right = (yback_goal_post[2][0] + yback_goal_post[3][0])/2
                
                # calculate midpoint for goal detection
                yx_midpoint = (yavg_x_left + (yavg_x_right - yavg_x_left)/2)

            # purple goal
            if len(p_saved_rects) == 2:
                # only looking at back goal
                if cv2.contourArea(p_saved_rects[0]) > cv2.contourArea(p_saved_rects[1]):
                    pback_goal_post = p_saved_rects[0]
                else:
                    pback_goal_post = p_saved_rects[1]

                # find x-coordinate of left and right bounds of [tilted] rectangle
                pavg_x_left = (pback_goal_post[0][0] + pback_goal_post[1][0])/2
                pavg_x_right = (pback_goal_post[2][0] + pback_goal_post[3][0])/2
                
                # calculate midpoint for goal detection
                px_midpoint = (pavg_x_left + (pavg_x_right - pavg_x_left)/2)
            

        # find corners
        g_mask = finding_objects.mask(frame, g_lower_bound1, g_upper_bound1)[0]
        b_mask = finding_objects.mask(frame, b_lower_bound1, b_upper_bound1)[0]
        g_center, g_radius = finding_objects.find_outline(frame, g_mask)
        b_center, b_radius = finding_objects.find_outline(frame, b_mask)

        # find ball
        ball_mask = finding_objects.mask(frame, r_lower_bound1, r_upper_bound1, r_lower_bound2, r_upper_bound2)[0]    
        ball_center, ball_radius = finding_objects.find_outline(frame, ball_mask)

        dims = [[ball_center, ball_radius], [g_center, g_radius], [b_center, b_radius]]

        for i in range(len(dims)):
            finding_objects.annotate_circle(frame, dims[i][0], dims[i][1])

        if not any(dim[0] == (0, 0) for dim in dims):
            cv2.line(frame, ball_center, g_center, (0,0,0), 2)
            cv2.line(frame, ball_center, b_center, (0,0,0), 2)
       
        """ 
        # determine conditions to differentiate goal and no goal
        if ball_radius != 0:
            cv2.putText(frame, f"{ball_radius}, ({ball_center[0]}, {ball_center[1]})", (100, 100), cv2.FONT_HERSHEY_TRIPLEX, 1.5, (0, 0, 0), 2)
            cv2.putText(frame, f"{yx_midpoint}, {px_midpoint}", (100, 150), cv2.FONT_HERSHEY_TRIPLEX, 1.5, (0, 0, 0), 2)
            cv2.waitKey(1)
        """
        
        
        # goal? if at any point in time, the center of the red ball is past the midway point 
        # (in the direction towards the wall) of the goal's rectangle, then that's a goal
        
        if yx_midpoint is not None and px_midpoint is not None:
            #print(yx_midpoint, px_midpoint, ball_center[0], y_goals, p_goals)
            if playing_status == True:
                if ball_center != (0,0):
                    if ball_center[0] <= yx_midpoint and 73 <= ball_radius <= 83:
                        p_goals += 1
                        just_scored = "purple"

                        display_message = True
                        msg_time = time.time()

                        # toggle goal tracking off after scoring
                        playing_status = False

                    elif ball_center[0] >= px_midpoint and 70 <= ball_radius <= 91 and ball_center[1] < 640 and ball_center[0] < 1890:
                        y_goals += 1
                        just_scored = "yellow"

                        display_message = True
                        msg_time = time.time()

                        # toggle goal tracking off after scoring
                        playing_status = False
        
        # display a banner for 2 seconds indicating who scored
        if display_message == True:
            if time.time() - msg_time > 2:
                display_message = False
            elif just_scored == "yellow":
                cv2.rectangle(frame, (0, 550), (2220, 660), (60, 200, 226), -1)
                cv2.putText(frame, "GOAL FOR TEAM YELLOW", (370, 635), cv2.FONT_HERSHEY_TRIPLEX, 3, (0,0,0), 2)
                cv2.waitKey(1)
            elif just_scored == "purple":
                cv2.rectangle(frame, (0, 550), (2220, 660), (222, 3, 173), -1)
                cv2.putText(frame, "GOAL FOR TEAM PURPLE", (370, 635), cv2.FONT_HERSHEY_TRIPLEX, 3, (255,255,255), 2)
                cv2.waitKey(1)
    
    
        cv2.imshow("Soccer in a box", frame)
        cv2.waitKey(1)

    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()