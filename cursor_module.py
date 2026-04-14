import pyautogui

def move_cursor(lmList, screen_w, screen_h):
    x, y = lmList[8]
    screen_x = screen_w * x / 640
    screen_y = screen_h * y / 480
    pyautogui.moveTo(screen_x, screen_y)