# Professional Web Application

A modern static website built with vanilla HTML, CSS, and JavaScript.

## Structure

- `index.html`: Main page with hero, about, services, contact
- `css/style.css`: Responsive professional UI style guide
- `js/app.js`: Mobile menu toggle, contact form validation + submission simulation

## How to run

1. Open `index.html` in your browser.

2. Run static server:
   - Python 3: `python -m http.server 8000`
   - Node: `npx serve .`

3. Run integrated Node backend (recommended):
   - `npm install`
   - `npm run start`
   - Open `http://localhost:3000`
## 4. Run Flask backend (alternative):
   - `python -m venv venv`
   - `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
   - `pip install -r requirements.txt`
   - `python app.py`
   - Open `http://localhost:5000`
## Notes

- Contact form posts to `/api/contact` and logs submissions server-side.
- No frontend build step required.
- Designed for quick deploy to static hosts and Node platforms.
