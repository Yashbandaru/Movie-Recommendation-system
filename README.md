# CineMatch — Movie Recommendation Web Application

Content-based recommendations using TF-IDF and cosine similarity on a hand-curated catalog of Hollywood and Indian films. Scores are text similarity, not ratings or measured prediction accuracy. No API key required.

## Windows / VS Code
Open the folder containing app.py, then run in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```
Open http://127.0.0.1:5000.

## API
GET /api/recommend?title=Interstellar&genre=Sci-Fi

## Render
Create a Python web service connected to your public GitHub repository. Branch main, root directory empty if app.py is at repository root, build command `pip install -r requirements.txt`, start command `gunicorn --bind 0.0.0.0:$PORT app:app`. Select free instance if offered. Copy the actual public URL from the dashboard after deployment.

## Tests
`python -m unittest test_app`
