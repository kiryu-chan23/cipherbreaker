from flask import Flask, send_from_directory, request, jsonify
import string
import base64
import codecs
from collections import Counter

app = Flask(__name__, static_folder="static")


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


# ---------------------------------------------------------------------------
# Frequency Analysis
# ---------------------------------------------------------------------------

@app.route("/api/frequency", methods=["POST"])
def frequency():
    text = request.get_json(force=True).get("text", "")
    letters = [c.upper() for c in text if c.isalpha()]
    total = len(letters)
    counts = Counter(letters)
    frequencies = {
        ch: {
            "count": counts.get(ch, 0),
            "percent": round(counts.get(ch, 0) / total * 100, 2) if total else 0,
        }
        for ch in string.ascii_uppercase
    }
    return jsonify({"frequencies": frequencies, "total": total})


# ---------------------------------------------------------------------------
# Caesar Brute Force
# ---------------------------------------------------------------------------

@app.route("/api/caesar", methods=["POST"])
def caesar():
    text = request.get_json(force=True).get("text", "")
    results = []
    for shift in range(1, 26):
        decoded = []
        for ch in text:
            if ch.isalpha():
                base = ord("A") if ch.isupper() else ord("a")
                decoded.append(chr((ord(ch) - base - shift) % 26 + base))
            else:
                decoded.append(ch)
        results.append({"shift": shift, "text": "".join(decoded)})
    return jsonify({"results": results})


# ---------------------------------------------------------------------------
# Vigenère Decode
# ---------------------------------------------------------------------------

@app.route("/api/vigenere", methods=["POST"])
def vigenere():
    body = request.get_json(force=True)
    text = body.get("text", "")
    key = body.get("key", "").upper().strip()

    if not key or not key.isalpha():
        return jsonify({"error": "Key must be non-empty alphabetic text"}), 400

    result = []
    key_idx = 0
    for ch in text:
        if ch.isalpha():
            shift = ord(key[key_idx % len(key)]) - ord("A")
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr((ord(ch) - base - shift) % 26 + base))
            key_idx += 1
        else:
            result.append(ch)

    return jsonify({"result": "".join(result)})


# ---------------------------------------------------------------------------
# Utilities
# ---------------------------------------------------------------------------

@app.route("/api/rot13", methods=["POST"])
def rot13():
    text = request.get_json(force=True).get("text", "")
    return jsonify({"result": codecs.encode(text, "rot_13")})


@app.route("/api/base64", methods=["POST"])
def base64_tool():
    body = request.get_json(force=True)
    text = body.get("text", "")
    action = body.get("action", "encode")
    try:
        if action == "encode":
            result = base64.b64encode(text.encode()).decode()
        else:
            result = base64.b64decode(text.encode()).decode()
        return jsonify({"result": result})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/api/hex", methods=["POST"])
def hex_tool():
    body = request.get_json(force=True)
    text = body.get("text", "")
    action = body.get("action", "encode")
    try:
        if action == "encode":
            result = text.encode().hex()
        else:
            result = bytes.fromhex(text.replace(" ", "")).decode()
        return jsonify({"result": result})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


if __name__ == "__main__":
    app.run(debug=True)
