import pyautogui
im = pyautogui.screenshot()
im.save('test.png')
print("Saved test.png explicitly")
