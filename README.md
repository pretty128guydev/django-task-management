# Task Manager (Django + DRF)

This is a simple task manager REST API built with Django and Django REST Framework.

Features:
- Create / update / delete tasks
- Assign tasks to users
- Mark tasks as completed
- Comment on tasks
- JWT authentication
- Swagger API docs

Quickstart

1. Create and activate a virtual environment (Windows PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install requirements:

```powershell
pip install -r requirements.txt
```

3. Run migrations and create a superuser:

If you're using the activated virtual environment, run:

```powershell
python manage.py makemigrations tasks
python manage.py migrate
python manage.py createsuperuser
```

If you prefer to call the venv Python explicitly (useful when not activated):

```powershell
.\.venv\Scripts\python.exe manage.py makemigrations tasks; .\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
```

Follow the prompts to create a superuser account (e.g., username: `admin`, password: `admin123`).

4. Run server:

```powershell
python manage.py runserver
```

5. API docs: `http://127.0.0.1:8000/docs/swagger/`

Authentication

Get JWT token at `POST /api/token/` with `username` and `password`.

Run tests:

```powershell
python manage.py test
```

## Testing Guide

### 1. Create Demo Users

**Option 1 (Easiest)** – run the automated script:
```powershell
python create_demo_users.py
```

This creates a demo users: **test** (all with password `test123`).

**Option 2** – use Django admin UI:
1. Go to `http://127.0.0.1:8000/admin/`
2. Log in with your **superuser** credentials (created in quickstart step 3)
3. Click "Users" → "Add User"
4. Create users with usernames like `test`, etc.

**Option 3** – use Django shell:
```powershell
python manage.py shell
```

```python
from django.contrib.auth import get_user_model
User = get_user_model()
User.objects.create_user(username='test', password='test123')
exit()
```

### 2. Get JWT Token

Once you have demo users created, get a token for API testing:

```powershell
$token = (Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/token/" -Method POST -ContentType "application/json" -Body '{"username":"test","password":"test123"}' | ConvertFrom-Json).access
$headers = @{ "Authorization" = "Bearer $token" }
```

Or using curl:
```powershell
curl -X POST http://127.0.0.1:8000/api/token/ `
  -H "Content-Type: application/json" `
  -d '{"username":"test","password":"test123"}'
```

### 3. Create a Task

```powershell
$body = @{
    title = "Build login form"
    description = "Create a responsive login form with validation"
} | ConvertTo-Json

$response = Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/tasks/" `
  -Method POST `
  -Headers $headers `
  -ContentType "application/json" `
  -Body $body

$task = $response.Content | ConvertFrom-Json
$taskId = $task.id
Write-Output "Task created with ID: $taskId"
```

Or curl:
```powershell
curl -X POST http://127.0.0.1:8000/api/tasks/ `
  -H "Authorization: Bearer $token" `
  -H "Content-Type: application/json" `
  -d '{"title":"Build login form","description":"Create responsive login form"}'
```

### 4. List All Tasks

```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/tasks/" `
  -Headers $headers | ConvertFrom-Json | ConvertTo-Json
```

### 5. Assign Task to Another User

**Quick way to list all registered users with their IDs:**
```powershell
python manage.py shell -c "from django.contrib.auth import get_user_model; [print(f'ID: {u.id}, {u.username}') for u in get_user_model().objects.all()]"
```

Then assign the task to a user (example: assign to user ID 2):
```powershell
$updateBody = @{ assigned_to_id = 2 } | ConvertTo-Json

Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/tasks/$taskId/" `
  -Method PATCH `
  -Headers $headers `
  -ContentType "application/json" `
  -Body $updateBody | ConvertFrom-Json | ConvertTo-Json
```

### 6. Add a Comment

```powershell
$commentBody = @{
    task = $taskId
    text = "Great task! I'll start working on this."
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/comments/" `
  -Method POST `
  -Headers $headers `
  -ContentType "application/json" `
  -Body $commentBody | ConvertFrom-Json | ConvertTo-Json
```

### 7. Mark Task as Completed

```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/tasks/$taskId/mark_complete/" `
  -Method POST `
  -Headers $headers | ConvertFrom-Json | ConvertTo-Json
```

### 8. Update Task Details

```powershell
$updateBody = @{
    title = "Build login form - v2"
    description = "Create responsive login form with 2FA support"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/tasks/$taskId/" `
  -Method PATCH `
  -Headers $headers `
  -ContentType "application/json" `
  -Body $updateBody | ConvertFrom-Json | ConvertTo-Json
```

### 9. Delete a Task

```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/tasks/$taskId/" `
  -Method DELETE `
  -Headers $headers
```

### 10. Test with Swagger UI

Open http://127.0.0.1:8000/docs/swagger/ and:
1. Click "Authorize" button
2. Obtain token from `/api/token/` endpoint
3. Paste token (without "Bearer " prefix)
4. Test endpoints interactively

### Feature Checklist

- ✅ **Authentication**: Obtain JWT via `/api/token/`
- ✅ **Create Task**: POST `/api/tasks/` with title & description
- ✅ **Read Tasks**: GET `/api/tasks/`
- ✅ **Update Task**: PATCH/PUT `/api/tasks/{id}/`
- ✅ **Delete Task**: DELETE `/api/tasks/{id}/`
- ✅ **Assign Task**: PATCH `/api/tasks/{id}/` with `assigned_to_id`
- ✅ **Mark Complete**: POST `/api/tasks/{id}/mark_complete/`
- ✅ **Add Comment**: POST `/api/comments/` with task & text
- ✅ **View Comments**: GET `/api/tasks/{id}/` (includes comments)
- ✅ **API Docs**: Swagger at `/docs/swagger/`
