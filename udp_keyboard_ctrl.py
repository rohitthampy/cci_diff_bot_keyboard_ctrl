"""
Controls the cci_diff_bott via udp using your keyboard's arrow keys
"""

import socket

from pynput import keyboard

UP_KEY = keyboard.Key.up
DOWN_KEY = keyboard.Key.down
LEFT_KEY = keyboard.Key.left
RIGHT_KEY = keyboard.Key.right

UDP_IP = "192.168.0.208"
UDP_PORT = 2390
MESSAGE = b"stop"


sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(5)



def on_press(key):
    message = "null"

    if key == UP_KEY:
        message = b"forward"

    elif key == DOWN_KEY:
        message = b"reverse"

    elif key == LEFT_KEY:
        message = b"turn_ccw" # turn counterclockwise

    elif key == RIGHT_KEY:
        message = b"turn_cw" # turn clockwise

    sock.sendto(message, (UDP_IP, UDP_PORT))

def on_release(key):

    if key == UP_KEY or key == DOWN_KEY or key == LEFT_KEY or key == RIGHT_KEY:
        message = b"stop"
        sock.sendto(message, (UDP_IP, UDP_PORT))


try:
    with keyboard.Listener(
        on_press=on_press,
        on_release=on_release
        ) as listener:
        listener.join()
except KeyboardInterrupt:
    sock.close()
