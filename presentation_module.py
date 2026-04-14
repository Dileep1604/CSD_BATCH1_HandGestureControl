import pyautogui
import time
def control_presentation(action):
    if action == "NEXT":
        pyautogui.press("right")
        time.sleep(0.5)
    elif action == "PREV":
        pyautogui.press("left")
        time.sleep(0.5)