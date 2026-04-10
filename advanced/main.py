import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

import requests
from tkinter import *
import config

_assets = Path(__file__).parent.parent


class QuoteApp:
    def __init__(self):
        self.window = Tk()
        self.window.title(config.WINDOW_TITLE)
        self.window.config(padx=config.WINDOW_PADX, pady=config.WINDOW_PADY)

        self.canvas = Canvas(
            width=config.CANVAS_WIDTH,
            height=config.CANVAS_HEIGHT,
            highlightthickness=0,
        )
        try:
            self._bg_img = PhotoImage(file=str(_assets / "background.png"))
            self.canvas.create_image(
                config.CANVAS_WIDTH // 2,
                config.CANVAS_HEIGHT // 2,
                image=self._bg_img,
            )
        except Exception:
            pass

        self._quote_item = self.canvas.create_text(
            config.CANVAS_WIDTH // 2,
            config.CANVAS_HEIGHT // 2,
            text=config.QUOTE_PLACEHOLDER,
            width=config.QUOTE_WRAP,
            font=config.QUOTE_FONT,
            fill=config.QUOTE_FILL,
        )
        self.canvas.grid(row=0, column=0)

        self._ron_img = PhotoImage(file=str(_assets / "ron swanson.png"))
        btn = Button(image=self._ron_img, highlightthickness=0, command=self.get_quote)
        btn.grid(row=1, column=0)

    def get_quote(self):
        response = requests.get(config.RON_API, timeout=config.REQUEST_TIMEOUT)
        response.raise_for_status()
        data = response.json()
        quote = data[0] if isinstance(data, list) and data else "No quote returned."
        self.canvas.itemconfig(self._quote_item, text=quote)

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    QuoteApp().run()
