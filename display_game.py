import cv2
import numpy as np
import time

width = 2250
height = 1950
number = 0

black_image = np.zeros((height, width, 3), dtype=np.uint8)
frame_change_time = time.time()

while True:
    #cv2.putText(black_image, str(number), (number, number), cv2.FONT_HERSHEY_SIMPLEX, 10, (255, 255, 0), 1)
    
    cv2.line(black_image, (0, 50), (2250, 50), (255,0,255), 2)
    cv2.line(black_image, (0, 1900), (2250, 1900), (0,255,255), 2)
    cv2.line(black_image, (50, 0), (50, 1950), (255,255,0), 2)
    cv2.line(black_image, (2150, 0), (2150, 1900), (0,0,255), 2)
    cv2.imshow("Live Black Screen", black_image)

    if time.time() - frame_change_time >= 3:
        cv2.circle(black_image, (number*10, number*10), 3*number, (255,255,255), 4)
        number += 1
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()