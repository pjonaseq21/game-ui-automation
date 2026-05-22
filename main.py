from HandleWindow import WindowManager
import time
def print_hi(name):
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    time.sleep(5)
    bot_1 = WindowManager()
    bot_1.locate_window()
    bot_1.get_roi_bounds()


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
