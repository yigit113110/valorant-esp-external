debug = False
import time
if debug:
    starttimerdebug = time.ctime()
print("starting")
print("before running this file, open while in match please \n or it will dont function good and will press random keys (for bypass)")
time.sleep(1)
print("1")
time.sleep(1)
print("2")
time.sleep(1)
print("3")
time.sleep(1)
print("4, starting")


if debug:
    print("importing libraries and defs/functions ")
x = {
    "os",
    "sys",
    "pyautogui",
    "Fore from colorama",
    "random",
    "binarytranslator.py",
    "bypasser1.py",
    "webbrowser",
}




import os
import sys

print("installing requireds")
if debug:
    os.system(f"{sys.executable} -m pip install pyautogui colorama   ")
    pass

if debug == False:
    os.system(f"{sys.executable} -m pip install pyautogui colorama --quiet ")
    pass

import pyautogui
from colorama import Fore
import random
import bypasser1
import binarytranslator
import webbrowser
pyautogui.FAILSAFE = False
if debug:
    print(Fore.RED("pyautogui failsafe closed"))
    time.sleep(0.4)


def scripty():
    while True:
        time.sleep(0.2)
        print("working")
        time.sleep(0.1)
        print("working")
        time.sleep(0.1)
        print("working")
        time.sleep(0.1)
        print("working")
        time.sleep(0.1)
        print("working")
        time.sleep(0.1)
        print("working")
        time.sleep(0.1)
        print("working")

        abcdef = pyautogui.pixelMatchesColor(100, 100, (255, 0, 0))
        if abcdef:
            pyautogui.leftClick()

        salocxyz = random.randint(1, 35)
        if salocxyz == 1:
            pyautogui.press("s")
            pyautogui.leftClick()

            pass


if debug:
    stcend = time.ctime()
    print(Fore.RED,"list = scripts (defs/functions) and libraries")
    print(Fore.RED,"succesfully imported {x}, loaded script(s) time passed = {starttimerdebug} to {stcend}")
print("starting to inject")
print(Fore.LIGHTGREEN_EX, "esp = (True or False) ")
cfg = input()
cfgred = cfg.upper()
if cfgred.startswith("T"):
    cfg = True
    pass
else:
    cfg = False
    pass
print(cfg)
if cfg:
    webbrowser.open("https://guns.lol/verification6")
    scripty()


