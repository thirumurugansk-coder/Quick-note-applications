# Quick Note Application

A one-page note-taking application built with **Python Flask**, **SQLite**, HTML, CSS, and JavaScript.

Users can write a note, save it to a database, and see all saved notes on the same page without reloading. Notes are displayed newest first. Empty notes are rejected by the server.

## Features

- Flask backend with SQLite database persistence
- `POST /notes` API to save a note
- `GET /notes` API to return all notes as JSON
- One-page interface with a text area and Save button
- JavaScript `fetch()` for saving and loading notes without a page reload
- Newest notes displayed first
- Server-side validation to reject empty or whitespace-only notes
- Responsive layout for desktop and mobile
- Notes remain stored after the Flask server restarts

## Project structure

```text
quick_note_application/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
└── screenshots/
    └── ADD_SCREENSHOT_HERE.txt
```

The SQLite database (`notes.db`) is created automatically the first time the application starts. It is intentionally excluded from Git.

## Requirements

- Python 3.9 or newer
- pip
- A web browser

## Setup and run

### 1. Extract the project ZIP

Extract the ZIP file, then open a terminal in the `quick_note_application` folder.

### 2. Create a virtual environment (recommended)

**Windows:**

```bash
py -m venv .venv
.venv\\Scripts\\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the application

```bash
python app.py
```

Open this address in your browser:

```text
http://127.0.0.1:5000
```

The database and notes table are created automatically when the app starts.

## API documentation

### Save a note

**Request**

```http
POST /notes
Content-Type: application/json
```

**JSON body**

```json
{
  "text": "Complete my project documentation"
}
```

**Success response:** HTTP `201 Created`

```json
{
  "id": 1,
  "text": "Complete my project documentation",
  "created_at": "2026-12-08T07:00:00+00:00"
}
```

The timestamp above is an example; the application generates the actual UTC timestamp when a note is saved.

**Empty note response:** HTTP `400 Bad Request`

```json
{
  "error": "Note cannot be empty."
}
```

### Get all notes

**Request**

```http
GET /notes
```

**Success response:** HTTP `200 OK`

```json
[
  {
    "id": 1,
    "text": "Complete my project documentation",
    "created_at": "2026-12-08T07:00:00+00:00"
  }
]
```

Notes are ordered newest first.

## How the application works

1. The browser loads the HTML page from Flask.
2. JavaScript sends a `GET /notes` request using `fetch()` and displays the saved notes.
3. When the user selects **Save note**, JavaScript sends the note text as JSON to `POST /notes`.
4. Flask checks that the request contains a non-empty string.
5. Flask stores the note and its creation timestamp in SQLite.
6. JavaScript reloads the note list using `GET /notes`, without refreshing the page.

## Testing checklist

- [ ] Start the application and confirm the page loads.
- [ ] Save a normal note and confirm it appears in the list.
- [ ] Save a second note and confirm it appears above the first note.
- [ ] Refresh the browser and confirm both notes remain.
- [ ] Stop and restart Flask; confirm the notes still remain.
- [ ] Try to save an empty note; confirm the browser shows a validation message.
- [ ] Send an empty request directly to `POST /notes`; confirm the server returns HTTP 400.
- [ ] Open `GET /notes` and confirm it returns a JSON array.

### Test server-side empty-note validation

With the application running, open another terminal and run:

```bash
curl -X POST http://127.0.0.1:5000/notes ^
  -H "Content-Type: application/json" ^
  -d "{\"text\":\"   \"}"
```

On Windows Command Prompt, this should return a `400` response and an error message. On macOS/Linux, use backslashes for line continuation or run the command on one line.

## Screenshot for submission

1. Run the application and open `http://127.0.0.1:5000`.
2. Save two or three example notes so the page shows the note composer and saved-note list.
3. Take a screenshot of the running application.
4. Save the image inside the `screenshots` folder, for example as `screenshots/quick-notes-demo.png`.
5. Remove `ADD_SCREENSHOT_HERE.txt` if you wish.

Do not submit a mockup in place of a screenshot of your running application.

## GitHub submission

1. Create a **public** repository on GitHub, for example `quick-note-application`.
2. Extract this ZIP file on your computer.
3. Open the extracted folder and confirm that `app.py`, `README.md`, `requirements.txt`, `templates`, and `static` are present.
4. Add your running-app screenshot to the `screenshots` folder.
5. Upload the project files and folders to the repository. You can use GitHub's **Add file → Upload files** option, or Git from the project folder:

```bash
git init
git add .
git commit -m "Build Quick Note Application"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/quick-note-application.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If Git asks you to sign in, complete GitHub authentication.

6. Open the repository in a private/incognito browser window to confirm it is public and the files are visible.
7. Copy the repository URL and paste it into the VirtualWorks submission field.

## Notes

- This is a development setup. Flask's built-in server is intended for local development, not production hosting.
- The database file is generated locally when you run the app. It is ignored by Git so your repository contains source code rather than personal test notes.
- Google Fonts are used for typography; the page still works if the font service is unavailable.
