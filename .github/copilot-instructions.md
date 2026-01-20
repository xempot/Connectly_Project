# Connectly Project - AI Agent Instructions

## Project Overview
**Connectly** is a Django REST API for social networking—managing users and their posts. The architecture follows Django conventions with a single `posts` app handling both User and Post entities.

### Stack
- **Django 6.0.1** with Django REST Framework
- **SQLite** database (db.sqlite3)
- Function-based views with `@csrf_exempt` decorators for JSON endpoints
- No serializers (raw JSON parsing in views)

---

## Architecture & Data Flow

### Models ([posts/models.py](posts/models.py))
- **User**: username, email (both unique), created_at timestamp
- **Post**: content, foreign key to User (CASCADE delete), created_at timestamp

### URL Routing
- **Project URLs** ([connectly_project/urls.py](connectly_project/urls.py)): Routes `/posts/` to app URLs, `/admin/` to Django admin
- **App URLs** ([posts/urls.py](posts/urls.py)): 
  - `POST /posts/users/create/` → create_user
  - `GET /posts/users/` → get_users
  - `POST /posts/posts/create/` → create_post
  - `GET /posts/posts/` → get_posts

### View Pattern ([posts/views.py](posts/views.py))
All views use raw JSON parsing and return `JsonResponse`:
```python
@csrf_exempt  # Required for POST endpoints
def create_user(request):
    data = json.loads(request.body)
    # Model.objects.create(**data)
    return JsonResponse({...}, status=201)
```
- **No validation framework used**—basic try/except error handling
- **No serializers**—manually select fields with `.values()`
- **CSRF exempted** on all POST endpoints (development pattern, security concern)

---

## Key Conventions

### Error Handling
- All views wrapped in try/except blocks
- Returns `JsonResponse({'error': str(e)}, status=XXX)`
- Standard status codes: 201 (created), 400 (bad request), 404 (not found), 405 (method not allowed), 500 (server error)

### JSON Response Pattern
- GET endpoints: Return list of objects or single object via `.values()`
- POST endpoints: Return `{'id': ..., 'message': '...'}` on success
- All responses use `safe=False` for list returns

### No REST Framework Serializers
Although `rest_framework` is installed, views don't use it. When extending, maintain this pattern or consider migrating to DRF serializers.

---

## Development Workflow

### Run Server
```bash
python manage.py runserver
```

### Create Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Database Access
```bash
python manage.py dbshell
python manage.py shell  # Django shell for model testing
```

---

## Adding New Features

1. **New Model**: Add to [posts/models.py](posts/models.py), run makemigrations/migrate
2. **New Endpoint**: 
   - Add view function in [posts/views.py](posts/views.py) with `@csrf_exempt` if POST
   - Add URL pattern in [posts/urls.py](posts/urls.py)
   - Follow existing JSON response pattern
3. **Model Validation**: Currently relies on database constraints (unique=True) and manual error handling

---

## Known Issues & Considerations

- **Security**: CSRF exemption on all POST endpoints is development-only; production needs CSRF tokens or authentication
- **No input validation**: Beyond database constraints; consider adding validation layer
- **No serializers**: REST Framework installed but unused; could simplify views with DRF serializers
- **Manual field selection**: Uses `.values()` to control response fields; error-prone if model changes
