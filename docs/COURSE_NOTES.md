# Course Notes — Day 33, Part 2

## Exercise: Build a Ron Swanson Quotes App using the Ron Swanson REST API

**Course:** 100 Days of Code: The Complete Python Pro Bootcamp (Dr. Angela Yu)
**Day:** 33 — Part 2
**Topic:** REST APIs, tkinter GUI, `requests` library

---

### Original Exercise Description

Build a desktop GUI application using **tkinter** that:

1. Displays a background image on a `Canvas` widget.
2. Shows a clickable button with a photo of Ron Swanson.
3. On each button click, fetches a random Ron Swanson quote from the
   [Ron Swanson Quotes API](https://ron-swanson-quotes.herokuapp.com/v2/quotes)
   and displays it on the canvas.

### API Used

- **Endpoint:** `https://ron-swanson-quotes.herokuapp.com/v2/quotes`
- **Method:** GET
- **Response:** JSON array with a single string, e.g. `["Fishing relaxes me."]`
- **Auth:** None required — public API

### Skills Practised

- Making HTTP GET requests with `requests`
- Parsing JSON responses
- Building a tkinter GUI with `Canvas`, `Button`, and `PhotoImage`
- Keeping `PhotoImage` references alive to prevent garbage collection
- Wiring a button command to a function that updates a canvas item
