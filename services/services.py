import random
from datetime import datetime

import qrcode


def get_roll() -> str:
    return str(random.randint(1, 100))


def get_coin() -> str:
    return random.choice(["орёл", "решка"])


def get_quote(quotes: list[str]) -> str:
    return random.choice(quotes)


def get_qr(text: str) -> str:
    text = text.replace("/qr", "").strip()
    img = qrcode.make(text)

    file_path = "qr.png"
    img.save(file_path)

    return file_path


def get_current_time() -> str:
    return datetime.now().strftime("%H:%M:%S")
