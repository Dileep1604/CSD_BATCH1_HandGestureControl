import pyautogui

def control_media(action):
    if action == "PLAY":
        pyautogui.press("space")
    elif action == "VOLUME_UP":
        pyautogui.press("volumeup")
    elif action == "VOLUME_DOWN":
        pyautogui.press("volumedown")