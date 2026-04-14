import cv2
import mediapipe as mp
import pyautogui
import math
import numpy as np
import screen_brightness_control as sbc

# Screen size
screen_w, screen_h = pyautogui.size()

# MediaPipe setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

# -----------------------------
# Helper Functions
# -----------------------------

def fingers_up(lmList):

    tips = [4,8,12,16,20]
    fingers = []

    if lmList[4][1] > lmList[3][1]:
        fingers.append(1)
    else:
        fingers.append(0)

    for tip in tips[1:]:
        if lmList[tip][2] < lmList[tip-2][2]:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers


def find_distance(p1,p2):

    x1,y1 = p1
    x2,y2 = p2

    return math.hypot(x2-x1,y2-y1)


# -----------------------------
# Main Loop
# -----------------------------

while True:

    success,img = cap.read()
    img = cv2.flip(img,1)

    rgb = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    lmList = []

    if result.multi_hand_landmarks:

        for handLms in result.multi_hand_landmarks:

            for id,lm in enumerate(handLms.landmark):

                h,w,c = img.shape
                cx,cy = int(lm.x*w), int(lm.y*h)

                lmList.append([id,cx,cy])

            mp_draw.draw_landmarks(img,handLms,mp_hands.HAND_CONNECTIONS)

    if len(lmList)!=0:

        fingers = fingers_up(lmList)

        thumb = (lmList[4][1],lmList[4][2])
        index = (lmList[8][1],lmList[8][2])
        middle = (lmList[12][1],lmList[12][2])
        pinky = (lmList[20][1],lmList[20][2])

        pinch_dist = find_distance(thumb,index)
        two_dist = find_distance(index,middle)
        spread = find_distance(index,pinky)

        # --------------------------------
        # Cursor Movement
        # --------------------------------
        if fingers == [0,1,0,0,0]:

            x = np.interp(index[0],[100,500],[0,screen_w])
            y = np.interp(index[1],[100,400],[0,screen_h])

            pyautogui.moveTo(x,y)

            cv2.putText(img,"Cursor Move",(10,40),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),3)

        # --------------------------------
        # Left Click
        # --------------------------------
        if fingers[1]==1 and fingers[2]==1 and two_dist < 30:

            pyautogui.click()

            cv2.putText(img,"Left Click",(10,80),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),3)

        # --------------------------------
        # Right Click
        # --------------------------------
        if fingers == [1,1,0,0,0]:

            pyautogui.rightClick()

            cv2.putText(img,"Right Click",(10,120),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),3)

        # --------------------------------
        # Screenshot
        # --------------------------------
        if pinch_dist < 25 or fingers == [1,1,1,1,1]:

            pyautogui.screenshot("gesture_screenshot.png")

            cv2.putText(img,"Screenshot",(10,160),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,0),3)

        # --------------------------------
        # Scroll
        # --------------------------------
        if fingers == [0,1,1,0,0]:

            pyautogui.scroll(40)

            cv2.putText(img,"Scroll",(10,200),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,255),3)

        # --------------------------------
        # Volume Up
        # --------------------------------
        if fingers == [1,0,0,0,0]:

            pyautogui.press("volumeup")

            cv2.putText(img,"Volume Up",(10,240),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,255),3)

        # --------------------------------
        # Volume Down
        # --------------------------------
        if fingers == [0,0,0,0,1]:

            pyautogui.press("volumedown")

            cv2.putText(img,"Volume Down",(10,280),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(255,100,0),3)

        # --------------------------------
        # Play / Pause
        # --------------------------------
        if fingers == [0,1,1,1,0]:

            pyautogui.press("space")

            cv2.putText(img,"Play/Pause",(10,320),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(0,200,100),3)

        # --------------------------------
        # Next Slide
        # --------------------------------
        if fingers == [1,0,0,0,1] or spread > 200:

            pyautogui.press("right")

            cv2.putText(img,"Next Slide",(10,360),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(100,200,255),3)

        # --------------------------------
        # Previous Slide
        # --------------------------------
        if spread > 300:

            pyautogui.press("left")

            cv2.putText(img,"Previous Slide",(10,400),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(0,150,255),3)

        # --------------------------------
        # Brightness Up
        # --------------------------------
        if lmList[0][2] < 200:

            sbc.set_brightness(80)

            cv2.putText(img,"Brightness Up",(10,440),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,255),3)

        # --------------------------------
        # Brightness Down
        # --------------------------------
        if lmList[0][2] > 400:

            sbc.set_brightness(30)

            cv2.putText(img,"Brightness Down",(10,480),
                        cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,255),3)

    cv2.imshow("Hand Gesture Control",img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()