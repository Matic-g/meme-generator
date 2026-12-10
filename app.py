import io
import os
import base64
from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)


def make_meme(file, top, bottom):
    # 1. odpremo naloženo sliko
    img = Image.open(file).convert("RGB")
    img.thumbnail((800, 800))
    w, h = img.size

    # 2. na sliko narišemo zgornji in spodnji tekst
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default(size=w // 10)
    style = dict(font=font, fill="white", stroke_width=3, stroke_fill="black")
    draw.text((w / 2, 10), top.upper(), anchor="ma", **style)
    draw.text((w / 2, h - 10), bottom.upper(), anchor="md", **style)

    # 3. sliko pretvorimo v base64, da jo lahko prikažemo v brskalniku
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    return base64.b64encode(buffer.getvalue()).decode()


@app.route("/", methods=["GET", "POST"])
def index():
    meme = None
    if request.method == "POST":
        file = request.files["image"]
        top = request.form.get("top_text", "")
        bottom = request.form.get("bottom_text", "")
        meme = make_meme(file, top, bottom)
    return render_template("index.html", meme=meme)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)