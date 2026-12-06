open -e app.py
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
from flask import Flask, render_template, request, jsonify, send_file
import asyncio, edge_tts, tempfile, os
from datetime import datetime

app = Flask(__name__)
state = {"lang": "bn", "pending_action": None}

async def generate_tts(text, lang, filepath):
    voice = "bn-BD-PradeepNeural" if lang == "bn" else "en-US-ChristopherNeural"
    await edge_tts.Communicate(text, voice).save(filepath)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/toggle_lang", methods=["POST"])
def toggle_lang():
    state["lang"] = "en" if state["lang"] == "bn" else "bn"
    msg = "English mode activated" if state["lang"] == "en" else "বাংলা মোড চালু হয়েছে"
    return jsonify({"lang": state["lang"], "reply": msg})

@app.route("/command", methods=["POST"])
def command():
    text = request.json.get("text", "").lower().strip()
    lang = state["lang"]
    open_url = None

    if state["pending_action"]:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে", "হুম"]):
            act = state["pending_action"]
            state["pending_action"] = None
            open_url = "https://youtube.com" if act == "youtube" else "https://google.com"
            reply = "কাজটি সম্পন্ন হয়েছে।" if lang == "bn" else "Done."
        else:
            state["pending_action"] = None
            reply = "ঠিক আছে, কাজটি বাতিল করা হলো।" if lang == "bn" else "Cancelled."
        return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        reply = "এখন সময় " + now if lang == "bn" else "The time is " + now
    elif any(x in text for x in ["তারিখ", "আজ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        reply = "আজ " + today if lang == "bn" else "Today is " + today
    elif any(x in text for x in ["ইউটিউব", "youtube"]):
        state["pending_action"] = "youtube"
        reply = "ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open YouTube? Say yes or no."
    elif any(x in text for x in ["গুগল", "google"]):
        state["pending_action"] = "google"
        reply = "গুগল খুলব? হ্যাঁ অথবা না বলো।" if lang == "bn" else "Open Google? Say yes or no."
    elif any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        reply = "হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if lang == "bn" else "Hello. I am JARVIS. How can I help?"
    else:
        reply = "এই কমান্ডটি এখনো আমার জানা নেই।" if lang == "bn" else "I do not know that command yet."

    return jsonify({"reply": reply, "lang": lang, "open_url": open_url})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)
    asyncio.run(generate_tts(data.get("text", ""), data.get("lang", "bn"), path))
    return send_file(path, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))



