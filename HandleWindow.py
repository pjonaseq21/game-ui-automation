import pygetwindow
import pygetwindow as gw
import pyautogui as pg
import ctypes


class WindowManager :
    def __init__(self, window_title="Tastria"):
        self.window_title = window_title
        self.window = None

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

    def get_roi_bounds(self):
        if not self.window:
            return None
        else:
            top = self.window.top
            left = self.window.left
            width =  self.window.width
            height = self.window.height
            center_x = left + (width // 2)
            center_y = top + (height // 2)
            roi_size = 200
            roi_left = center_x - (roi_size // 2)
            roi_top = center_y - (roi_size // 2)
            im = pg.screenshot(region=(roi_left, roi_top, roi_size, roi_size))
            im.save(self.window_title + ".png")
            print(width, " ", height)

