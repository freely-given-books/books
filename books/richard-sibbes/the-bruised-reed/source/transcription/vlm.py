"""Ask a local vision model (Ollama, gemma4:31b on its own server: $VLM_URL) which reading the 1635
page shows for one word. The crop is the whole line with the word boxed in red (after Grace
Abounding's vlm.py)."""
import base64, io, json, os, re, time, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw

W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
URL = os.environ.get("VLM_URL", "http://127.0.0.1:11435") + "/api/chat"
RULES = ("This is a line from a book printed in London in 1635. Old spelling is normal; do not "
         "modernize it (hee, wee, bee, owne, sinne are all possible). The long s (ſ) looks like an f "
         "without the crossbar on the right: it is an s, so a word printed with it is spelled with s "
         "(ſhall = shall, never fhall). A word broken at a line's end is shown as two boxes, the end of "
         "one line above the start of the next: read the two parts as one word. Capitals matter: CHRIST in capitals is not Christ. A line over a "
         "vowel (ē) stands for a following m or n.")


def crop(frame, line_box, word_box, pad=30):
    im = Image.open(W / f"ocr-1635/pages/{frame:06d}.png").convert("RGB")
    x0, y0, x1, y1 = line_box
    c = im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))
    d = ImageDraw.Draw(c)
    ox, oy = max(0, x0 - pad), max(0, y0 - pad)
    wx0, wy0, wx1, wy1 = word_box
    d.rectangle((wx0 - ox - 6, wy0 - oy - 6, wx1 - ox + 6, wy1 - oy + 6), outline=(220, 0, 0), width=4)
    if c.width > 1400:
        c = c.resize((1400, int(c.height * 1400 / c.width)))
    buf = io.BytesIO(); c.save(buf, "PNG")
    return base64.b64encode(buf.getvalue()).decode()


def crop2(frame, w):
    """A word, boxed, on its line; a word broken over two lines: both lines, one above the other."""
    def one(lb, b):
        x, y, bw, bh = b
        return Image.open(io.BytesIO(base64.b64decode(crop(frame, lb, (x, y, x + bw, y + bh)))))
    if not w.get("box0"):
        x, y, bw, bh = w["box"]
        return crop(frame, w["lbox"], (x, y, x + bw, y + bh))
    a, b = one(w["lbox0"], w["box0"]), one(w["lbox"], w["box"])
    c = Image.new("RGB", (max(a.width, b.width), a.height + b.height + 10), "white")
    c.paste(a, (0, 0)); c.paste(b, (0, a.height + 10))
    buf = io.BytesIO(); c.save(buf, "PNG")
    return base64.b64encode(buf.getvalue()).decode()


def ask(model, img, prompt):
    body = {"model": model, "stream": False, "think": False,
            "options": {"temperature": 0, "num_predict": 200, "num_ctx": 4096},
            "messages": [{"role": "user", "content": prompt, "images": [img]}]}
    req = urllib.request.Request(URL, json.dumps(body).encode(), {"Content-Type": "application/json"})
    t = time.time()
    out = json.loads(urllib.request.urlopen(req, timeout=600).read())
    return out["message"]["content"].strip(), time.time() - t


def choose(model, img, options):
    letters = "ABCDEFG"
    opts = "\n".join(f"{letters[i]}. {o}" for i, o in enumerate(options))
    ans, dt = ask(model, img, RULES + " Which reading matches, letter for letter, the word inside the "
                  f"red box? Answer with the letter alone.\n{opts}")
    m = re.search(r"\b([A-G])\b", ans)
    return (options[letters.index(m[1])] if m and letters.index(m[1]) < len(options) else None), dt


def read_word(model, img):
    ans, dt = ask(model, img, RULES + " Transcribe only the word inside the red box, exactly as "
                  "printed, keeping its capitals and old spelling (write ſ as s). Answer with the word alone.")
    return re.sub(r"[\"'*`]", "", ans.split("\n")[-1]).strip(), dt
