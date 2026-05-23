from HandleWindow import WindowManager
import time
import random
def print_hi(name):
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':

    fish=0
    time.sleep(5)
    bot_1 = WindowManager()
    state = "STARTFISHING"
    pause =0

    if bot_1.locate_window():
        print("Window located")
        bot_1.get_roi_bounds()


        while True:
            time.sleep(0.03)
            timestamp = time.time()
            if timestamp < pause:
                continue
            if state == "STARTFISHING":
                bot_1.press_space("1")
                time.sleep(random.uniform(0.15, 0.45))
                bot_1.press_space("space")
                pause = timestamp + random.uniform(2.5, 3.5)
                state = "WATCHING"
            elif state == "WATCHING":
                if bot_1.find_opencv_match():
                    time.sleep(random.uniform(0.15, 0.45))
                    bot_1.press_space("space")
                    pause = timestamp + random.uniform(3.5, 5.5)
                    state = "ENDFISHING"
            elif state == "ENDFISHING":
                fish += 1
                if fish > 30:
                    fish = 0
                    state = "CLEANING"
                else:
                    state = "STARTFISHING"
            elif state == "CLEANING":
                bot_1.clean_eq()
                pause = timestamp + 1.0
                state = "STARTFISHING"






# See PyCharm help at https://www.jetbrains.com/help/pycharm/
