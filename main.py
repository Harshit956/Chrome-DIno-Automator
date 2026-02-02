import pyautogui
from PIL import Image, ImageGrab
import time

def hit(key):
    pyautogui.press(key)
    return

def isCollide(data):
    # Rectangle for birds
    for x in range(185, 255):
        for y in range(405, 425):
            if data[x, y] == (172, 172, 172) or data[x, y] == (172, 172, 172, 1):
                pyautogui.keyDown('down')
                time.sleep(0.2)
                pyautogui.keyUp('down')
                return
    
    # Rectangle for cactus
    for x in range(225, 275):
        for y in range(490, 510):
            if data[x, y] == (172, 172, 172) or data[x, y] == (172, 172, 172, 1):
                hit('up')
                return
    return

if __name__ == '__main__':
    time.sleep(3)
    hit('up')

    while True:
        image = ImageGrab.grab()
        data = image.load()
        isCollide(data)
            

'''

        # Draw the rectangle for cactus
        for x in range(205, 275):
            for y in range(490, 510):
                data[x, y] = 0

        # Draw the rectangle for birds
        for x in range(185, 255):
            for y in range(405, 425):
                data[x, y] = 0
        
        image.show()
        break

'''