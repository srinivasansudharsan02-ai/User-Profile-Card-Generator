# Profile Card Builder

A simple responsive web application built with Python Flask, HTML, CSS, and JavaScript. Users submit their name, bio, and image URL. The Flask backend validates the data and returns a JSON response, which the page uses to build a formatted profile card without reloading.

## Features

- Form fields for name, bio, and image URL.
- Sends form data to `POST /profile` as JSON using `fetch()`.
- Server-side validation for required fields.
- Bio length limited to 300 characters.
- Image URL must be a valid HTTPS URL beginning with `https://`.
- Returns the validated profile as JSON.
- Displays a profile card without refreshing the page.
- Uses `textContent` for user-provided text so HTML-like text is displayed safely.
- Shows clear validation and request error messages.

## Requirements

- Python 3.9 or newer
- pip

## Setup and run

1. Extract the project ZIP and open a terminal in the `profile_card_app` folder.
2. (Optional) Create a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows:

   ```bash
   venv\Scripts\activate
   ```

   macOS/Linux:

   ```bash
   source venv/bin/activate
   ```

3. Install Flask:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python app.py
   ```

5. Open the app in your browser:

   http://127.0.0.1:5000

## API

### `POST /profile`

Send a JSON request:

```json
{
  "name": "Alex",
  "bio": "I am learning Python and web development.",
  "image_url": "https://example.com/profile.jpg"
}
```

A successful response returns the validated profile as JSON. Invalid requests return HTTP `400` with an `errors` object containing the validation messages.

## Project structure

```text
profile_card_app/
├── app.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html
```
