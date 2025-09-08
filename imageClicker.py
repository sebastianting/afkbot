import pyautogui 
import cv2
import numpy as np
from PIL import Image 
import time
import keyboard 

pyautogui.PAUSE = 0.07
delay_seconds = 2
time.sleep(delay_seconds)
running = True

def stop_script():
    global running 
    running = False

keyboard.add_hotkey('esc', stop_script)
while running:

    im = pyautogui.screenshot()
    im.save('screenie.png')
    image_window = "Source Image"
    result_window = "Result window"

    imageDetect = cv2.imread('screenie.png')
    template = cv2.imread('template.png',cv2.IMREAD_UNCHANGED)
    template_rgb = template[:,:,:3]
    alpha = template[:,:,3]
    _, mask = cv2.threshold(alpha, 1, 255, cv2.THRESH_BINARY)

    x1, y1 = 518,373
    x2, y2 = 1351, 879
    imageDetect_rgb = imageDetect[y1:y2, x1:x2] 

    img_display = imageDetect_rgb.copy()

    result = cv2.matchTemplate(imageDetect_rgb, template_rgb, cv2.TM_SQDIFF_NORMED, mask=mask)
    _minVal, _maxVal, minLoc, maxLoc = cv2.minMaxLoc(result,None)

    matchLoc = minLoc
    print(f"Best match value: {_minVal}")   
        
    h, w = template_rgb.shape[:2]  # Get height and width from the RGB template

    click_y = matchLoc[1] + (h//2) + y1 

    if _minVal < 0.2:
        validMatch = True
    else:
        validMatch = False
    if validMatch == True:
        pyautogui.moveTo(matchLoc[0]+ (w //2) + x1, matchLoc[1]+ (h//2) + y1)
        validMatch = False
        for i in range(4): 
             pyautogui.click()
    else: 
        print("no good matches")
    minute = 60
    time.sleep(minute*2) 

    

