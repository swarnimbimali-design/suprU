FOR SUPRU — website source

Included 10 uploaded photos in static/photos.

Run locally:
1. Install Python 3.10+.
2. In this folder run: pip install -r requirements.txt
3. Run: python app.py
4. Open http://127.0.0.1:5000

Publish online:
1. Upload this folder's contents to a GitHub repository.
2. Create a web service on Render and connect the repository.
3. Build command: pip install -r requirements.txt
4. Start command: gunicorn app:app
5. Render will provide a public URL to share.

The answer checks are a fun gate, not strong security. Anyone with access to the public page can view its photos after unlocking.
