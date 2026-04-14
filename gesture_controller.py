import pyautogui
import math

class GestureController:

    def __init__(self):

        pyautogui.FAILSAFE = False

    def move_cursor(self, x, y):

        pyautogui.moveTo(x, y)

    def left_click(self):

        pyautogui.click()

    def right_click(self):

        pyautogui.rightClick()

    def screenshot(self):

        pyautogui.screenshot("gesture_screenshot.png")

    def next_slide(self):

        pyautogui.press("right")

    def previous_slide(self):

        pyautogui.press("left")

    def distance(self, p1, p2):

        x1, y1 = p1
        x2, y2 = p2

        return math.hypot(x2 - x1, y2 - y1)