import random

import pyautogui
import pygetwindow as gw
import pyautogui as pg
import cv2
import numpy as np
import time
import random
import pydirectinput as pdi


class WindowManager :
    def __init__(self, window_title="Tastria"):
        self.window_title = window_title
        self.window = None
    def press_space(self,keyword):
        pdi.keyDown(keyword)
        time.sleep(random.uniform(0.05, 0.15))
        pdi.keyUp(keyword)
    def locate_window(self):
        try:
            self.window = gw.getWindowsWithTitle(self.window_title)[0]
            if not self.window:
                print("nie znaleziono okna")
            if self.window.isMinimized:
                print("powieksz okno gry")
            return True
        except Exception as e:
            print(e)
            return False
    def find_opencv_match(self):
        im = pg.screenshot(region=(self.roi_left, self.roi_top, self.roi_size, self.roi_size))
        open_cv_image = np.array(im)
        roi_img = cv2.cvtColor(open_cv_image, cv2.COLOR_RGB2BGR)


        lower_white = np.array([240, 240, 240])
        upper_white = np.array([255, 255, 255])

        white_mask = cv2.inRange(roi_img, lower_white, upper_white)

        white_pixels = cv2.countNonZero(white_mask)

        cv2.imshow("podglad ", white_mask)
        cv2.waitKey(1)

        print("Liczba białych pikseli:", white_pixels)

        if white_pixels > 150:
            return True
    def get_roi_bounds(self):
        if not self.window:
            return None
        else:
            top = self.window.top
            left = self.window.left
            width =  self.window.width
            height = self.window.height
            center_x = left + (width // 2)
            center_y = top + ((height // 2) -120)
            self.roi_size = 70
            self.roi_left = center_x - (self.roi_size // 2)
            self.roi_top = center_y - (self.roi_size // 2)

    def clean_eq(self):
        columns = 5
        rows = 9
        slot_step=32
        start_x = self.window.left + self.window.width - 160
        start_y = self.window.top + (self.window.height // 2) + 100
        for row in range(5):
            for col in range(5):
                target_x = start_x + (col * slot_step)
                target_y = start_y + (row * slot_step)
                self.right_click_at(target_x, target_y)
                time.sleep(0.1)
    def right_click_at(self, x, y):
        random_x = x + random.randint(-5, 5)
        random_y = y + random.randint(-5, 5)
        pdi.moveTo(random_x, random_y)
        time.sleep(random.uniform(0.05, 0.15))
        pdi.rightClick()