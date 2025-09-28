# Simple Flask Users REST API

This small project demonstrates a basic REST API for managing users using Flask and an in-memory store.

How to run

- Create a virtualenv and install dependencies:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt
```

- Start the app:

```powershell
python app.py
```

API endpoints

- GET /users - list users
- GET /users/<id> - get a user
- POST /users - create a user (JSON body: name, email)
- PUT /users/<id> - update a user (JSON body with fields to change)
- DELETE /users/<id> - delete a user

Example curl (Windows PowerShell):

```powershell
curl -X POST -H "Content-Type: application/json" -d '{"name":"Alice","email":"alice@example.com"}' http://127.0.0.1:5000/users
curl http://127.0.0.1:5000/users
```

Notes

- This uses an in-memory dictionary; restarting the app clears data.
- For production use, replace the store with a persistent database and add input validation/auth.
