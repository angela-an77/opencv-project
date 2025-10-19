[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/rgnQFwDS)
# OpenCV-Project: Soccer in a Box
Chapter Functions:
    Chapter 5: Drawing
        - 5.1: Lines and Rectangles --> cv2.line(), cv2.rectangle()
        - 5.2: Circles --> cv2.circle()

    Chapter 6: Image Processing
        - 6.3: BitWise Operations/6.4: Masking --> cv2.bitwise_or(), cv2.bitwise_and()
        - 6.6: Color Spaces --> cv2.cvtColor()

    Chapter 8: Smoothing and Blurring
        - 8.2: Gaussian --> cv2.GaussianBlur()

    Chapter 11:
        - 11.1: Counting Coins aka Contours --> cv2.findContours(), cv2.drawContours(), cv2.minEnclosingCircle()

    Other functions not included in the textbook:
        - Morphology: cv2.getStructuringElement(), cv2.morphologyEx(), cv2.dilate
        - cv2.VideoCapture(0)
        - cv2.setMouseCallback()
        - cv2.minAreaRect() & cv2.boxPoints() --> like cv2.boundingRect() from Chapter 11.1 but deals with tilted rectangles better by minimizing area
        - cv2.inRange()
        - cv2.contourArea()
        - cv2.putText()

# How to play
After running soccer_in_a_box.py in the command line, there will be a countdown before the game actually starts. Before the countdown ends, the box/field (or at least the part that the camera can see) must be cleared of any purple or yellow things, so that the camera doesn't accidentally identify and set that thing's area as one of the goal posts. Hit the ball into the other side's goal with the corresponding colored baton. A banner and a scoreboard will display that a goal has been scored and by which team. After scoring a goal, in order to resume play, you must click the yellow "Play Again?" rectangle in the top right corner. Reset the ball during this time too. Notice that during game play, the rectangle is green and says "Playing...", indicating that a goal can be scored and will be tracked. The timer is just a fun scoreboard feature; there is no time limit. To see the program in action, watch here: https://drive.google.com/file/d/1HMNJH8cZir_H2oFSiXnhseucSB10sFG7/view?usp=sharing. Also, display_game.py and morphing_perspective.py are not used in my game.


    