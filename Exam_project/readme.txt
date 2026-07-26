POSTMAN LINK: https://documenter.getpostman.com/view/50966000/2sBY4Qtfpn

6th Exam Project - Django REST Framework API
======================================

This project is a Django REST Framework (DRF) based backend application for a social-style content platform.
It includes user authentication, profile management, follow/unfollow functionality, post creation, likes, comments, search, filtering, and interactive API documentation.

Project Overview
----------------

Features:
- User registration, login, logout, and JWT authentication
- User profile view/update
- Follow and unfollow users
- Create, view, update, delete, and list posts
- Like and unlike posts
- Add, view, update, and delete comments
- Search posts by title or body
- Filter posts by category, author, and ordering
- Media upload support for user/profile and posts
- API docs using Swagger and ReDoc

Technologies Used
-----------------
- Python
- Django
- Django REST Framework
- Simple JWT
- drf-spectacular

Project Structure
-----------------
- users/ : authentication, profiles, follow system
- posts/ : posts, comments, likes, categories
- baseapp/ : API documentation routes
- core/ : project settings and URL configuration

Setup Instructions
-----------------
1. Navigate to the project folder:
   cd Exam_project

2. Create and activate a virtual environment:
   python -m venv venv
   venv\Scripts\activate

3. Install dependencies:
   pip install django djangorestframework djangorestframework-simplejwt drf-spectacular drf-spectacular-sidecar Pillow

4. Apply database migrations:
   python manage.py migrate

5. Create a superuser (optional):
   python manage.py createsuperuser

6. Run the development server:
   python manage.py runserver

API Endpoints
-------------
User endpoints:
- POST /users/signup
- POST /users/login
- GET /users/profile
- PATCH /users/profile
- POST /users/logout
- POST /users/token_refresh
- POST /users/follow_toggle/<id>
- GET /users/follow_list/<id>

Post endpoints:
- POST /posts/create_list
- GET /posts/create_list
- GET /posts/update_delete_detail/<id>
- PATCH /posts/update_delete_detail/<id>
- DELETE /posts/update_delete_detail/<id>
- POST /posts/like_dislike/<id>
- POST /posts/comment_post_list/<id>
- GET /posts/comment_post_list/<id>
- PATCH /posts/comment_delete_update/<id>
- DELETE /posts/comment_delete_update/<id>
- GET /posts/search
- GET /posts/filter

API Documentation
-----------------
- Swagger UI: /api/docs/swagger/
- ReDoc: /api/docs/redoc/
- OpenAPI schema JSON: /api/schema/

Notes
-----
- JWT authentication is enabled by default for protected endpoints.
- Media files are stored under the media/ directory.
- The project is currently configured for development use with SQLite.
