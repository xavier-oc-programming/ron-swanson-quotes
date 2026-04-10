from tkinter import *
from pathlib import Path
import requests

RON_API = "https://ron-swanson-quotes.herokuapp.com/v2/quotes"

_assets = Path(__file__).parent.parent


def get_quote():
    # Fetch a random Ron Swanson quote and update the canvas text
    response = requests.get(RON_API, timeout=10)
    response.raise_for_status()
    data = response.json()         # ["Quote here"]
    quote = data[0] if isinstance(data, list) and data else "No quote returned."
    canvas.itemconfig(quote_text, text=quote)


# ---------------- UI ----------------
window = Tk()
window.title("Ron Swanson Says...")
window.config(padx=50, pady=50)

canvas = Canvas(width=300, height=414, highlightthickness=0)
try:
    background_img = PhotoImage(file=str(_assets / "background.png"))
    canvas.create_image(150, 207, image=background_img)
    # keep a reference to avoid garbage collection
    window.background_img = background_img
except Exception:
    pass

quote_text = canvas.create_text(
    150,
    207,
    text="Click Ron for a quote",
    width=250,
    font=("Arial", 22, "bold"),
    fill="white",
)
canvas.grid(row=0, column=0)

# Button image (ron swanson.png must be in the same folder)
ron_img = PhotoImage(file=str(_assets / "ron swanson.png"))
window.ron_img = ron_img  # keep reference
ron_button = Button(image=ron_img, highlightthickness=0, command=get_quote)
ron_button.grid(row=1, column=0)

window.mainloop()
