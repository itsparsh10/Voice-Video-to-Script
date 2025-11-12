# Transcribers Project - Complete Documentation

## Table of Contents
1. [Project Overview](#project-overview)
2. [Technology Stack](#technology-stack)
3. [Project Structure](#project-structure)
4. [Architecture](#architecture)
5. [Database Schema](#database-schema)
6. [API Endpoints](#api-endpoints)
7. [Frontend Pages](#frontend-pages)
8. [Features](#features)
9. [Installation & Setup](#installation--setup)
10. [Configuration](#configuration)
11. [Usage Guide](#usage-guide)
12. [Development Details](#development-details)
13. [File Structure Details](#file-structure-details)

---

## Project Overview

**Transcribers** is a Django-based web application that provides audio and video transcription services using OpenAI's Whisper AI model. The application allows users to upload audio/video files and receive text transcriptions automatically.

### Key Capabilities
- Upload audio/video files (MP4, AVI, MOV, MP3, WAV)
- Automatic transcription using Whisper AI
- User authentication system (frontend mock implementation)
- Admin dashboard for managing users and sessions
- Download transcriptions as text files
- Copy transcriptions to clipboard

---

## Technology Stack

### Backend
- **Framework**: Django 5.2.6
- **API Framework**: Django REST Framework 3.16.1
- **AI Model**: OpenAI Whisper (openai-whisper==20250625)
- **Database**: SQLite3 (development)
- **Python Version**: Compatible with Python 3.8+

### Frontend
- **Templates**: Django Templates
- **Styling**: Inline CSS with modern design
- **JavaScript**: Vanilla JavaScript (ES6+)
- **Icons**: SVG icons and emojis

### Dependencies
- **torch**: 2.8.0 (PyTorch for Whisper)
- **numpy**: 2.2.6
- **ffmpeg-python**: 0.2.0 (for audio/video processing)
- **python-magic**: 0.4.27 (file type detection)

---

## Project Structure

```
Transcribers/
├── manage.py                 # Django management script
├── db.sqlite3                # SQLite database
├── requirements.txt          # Python dependencies
├── transcriber/              # Main Django project directory
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py              # Root URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── transcription/           # Main application
│   ├── __init__.py
│   ├── models.py            # Database models
│   ├── views.py             # View logic
│   ├── urls.py              # App URL routing
│   ├── serializers.py       # DRF serializers
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App configuration
│   ├── tests.py             # Test cases
│   ├── migrations/          # Database migrations
│   │   ├── 0001_initial.py
│   │   └── 0002_transcription_url.py
│   └── templates/           # HTML templates
│       └── transcription/
│           ├── index.html   # Home/upload page
│           ├── login.html   # Login page
│           ├── createAccount.html  # Registration page
│           └── admin.html   # Admin dashboard
└── media/                    # Media files storage
    ├── uploads/             # Uploaded audio/video files
    └── tmp/                 # Temporary files
```

---

## Architecture

### System Architecture

```
┌─────────────────┐
│   Web Browser   │
│  (Frontend UI)  │
└────────┬────────┘
         │ HTTP Requests
         ▼
┌─────────────────┐
│  Django Server  │
│  (URL Routing)  │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌────────┐ ┌──────────────┐
│ Views  │ │  REST API     │
│(Pages) │ │  Endpoints    │
└───┬────┘ └──────┬───────┘
    │             │
    ▼             ▼
┌─────────────────────────┐
│   Business Logic        │
│  (Transcription Service)│
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│   OpenAI Whisper Model  │
│   (AI Transcription)    │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│   SQLite Database        │
│   (Data Persistence)     │
└─────────────────────────┘
```

### Request Flow

1. **User Upload Flow**:
   - User selects/drops file → Frontend JavaScript
   - File sent via FormData → POST `/api/transcription/upload/`
   - Django receives file → Creates Transcription model instance
   - File saved to `media/uploads/`
   - Whisper model transcribes file
   - Transcript saved to database
   - JSON response with transcript → Frontend displays result

2. **Page Rendering Flow**:
   - User navigates to URL → Django URL router
   - Matches URL pattern → Calls appropriate View
   - View renders template → Returns HTML response
   - Browser displays page → JavaScript enhances interactivity

---

## Database Schema

### Transcription Model

```python
class Transcription(models.Model):
    id          # BigAutoField (Primary Key)
    file        # FileField (uploaded audio/video file)
    transcript  # TextField (transcription text, nullable)
    url         # URLField (optional URL, nullable)
    created_at  # DateTimeField (auto-generated timestamp)
```

**Field Details**:
- `id`: Auto-incrementing primary key
- `file`: Stores uploaded files in `media/uploads/` directory
- `transcript`: Stores the transcribed text (populated after processing)
- `url`: Optional URL field (added in migration 0002)
- `created_at`: Automatically set when record is created

**Database**: SQLite3 (`db.sqlite3`)

---

## API Endpoints

### REST API Endpoints

#### 1. Upload and Transcribe
- **URL**: `/api/transcription/upload/`
- **Method**: `POST`
- **Content-Type**: `multipart/form-data`
- **Request Body**:
  ```javascript
  FormData {
    file: <File object>
  }
  ```
- **Response** (Success - 201):
  ```json
  {
    "id": 1,
    "file": "/media/uploads/audio.mp3",
    "transcript": "Transcribed text here...",
    "url": null,
    "created_at": "2025-01-15T10:30:00Z"
  }
  ```
- **Response** (Error - 400):
  ```json
  {
    "error": "No file uploaded"
  }
  ```

### URL Routing

#### Root URLs (`transcriber/urls.py`)
- `/` → Includes `transcription.urls`
- `/admin/` → Django admin interface
- `/api/transcription/` → Includes `transcription.urls` (API routes)

#### App URLs (`transcription/urls.py`)
- `/` → `HomeView` (index.html)
- `/login/` → `LoginView` (login.html)
- `/create-account/` → `CreateAccountView` (createAccount.html)
- `/admin/` → `AdminView` (admin.html)
- `/upload/` → `TranscribeView` (API endpoint)

---

## Frontend Pages

### 1. Home Page (`index.html`)
**Route**: `/`

**Features**:
- File upload interface with drag-and-drop support
- Supported formats: MP4, AVI, MOV, MP3, WAV
- Real-time loading indicator
- Transcription result display
- Copy to clipboard functionality
- Download transcript as .txt file
- Beautiful gradient background with animations

**Key JavaScript Functions**:
- `uploadAndTranscribe(file)`: Handles file upload and transcription
- `downloadTranscriptAsTxt()`: Downloads transcript as text file
- `copyTranscriptToClipboard()`: Copies transcript to clipboard

**UI Components**:
- Upload drop zone
- Format chips (MP4, AVI, MOV, MP3, WAV)
- Loading spinner
- Result card with transcript display
- Action buttons (Copy, Download)
- Toast notifications

### 2. Login Page (`login.html`)
**Route**: `/login/`

**Features**:
- Email and password authentication
- Password visibility toggle
- "Keep me signed in" checkbox
- Google OAuth button (UI only)
- Link to create account page
- Mock authentication using localStorage
- Role-based redirection (admin/manager → admin panel, user → home)

**Mock Users**:
- `admin@example.com` / `admin123` → Admin role
- `manager@example.com` / `manager123` → Manager role
- `user@example.com` / `user123` → User role

**JavaScript Functions**:
- `handleLogin(event)`: Processes login form submission
- `togglePassword()`: Toggles password visibility
- `checkAuthStatus()`: Checks if user is already logged in
- `redirectBasedOnRole()`: Redirects based on user role

### 3. Create Account Page (`createAccount.html`)
**Route**: `/create-account/`

**Features**:
- User registration form
- Full name, email, password, confirm password fields
- Password visibility toggles
- Email validation
- Password strength check (minimum 6 characters)
- Google OAuth button (UI only)
- Link to login page
- Stores users in localStorage

**JavaScript Functions**:
- `handleSignup()`: Processes registration
- `togglePassword(id)`: Toggles password visibility
- `isValidEmail()`: Validates email format
- `showMessage()`: Displays success/error messages

### 4. Admin Dashboard (`admin.html`)
**Route**: `/admin/`

**Features**:
- Dashboard statistics cards:
  - Live Users
  - Total Users
  - Pending Questions
  - Today's Logins
  - Total Sessions
- User Login Sessions table with:
  - User name and email
  - Status (Active/Inactive)
  - Login time
  - Last activity
  - Session duration
  - Actions (End session)
- Search functionality for sessions
- Status filtering (All/Active/Inactive)
- Pagination for sessions table
- Tabs:
  - New Users
  - Logged-in Users
  - Feedback Approval (with pending count badge)
- Add User modal with role selection (Admin/Manager/User)
- Auto-refresh functionality
- Logout and Home navigation buttons

**JavaScript Functions**:
- `fetchUserSessions()`: Retrieves user session data
- `refreshDashboardStats()`: Updates dashboard statistics
- `searchSessions()`: Searches sessions by name/email
- `filterByStatus()`: Filters sessions by status
- `endSession()`: Ends a user session
- `approveFeedback()`: Approves pending feedback (admin only)
- `openAddUserModal()`: Opens user creation modal
- `showTab()`: Switches between tabs

**Mock Data**:
- All dashboard data is currently mocked using JavaScript
- No actual backend integration for admin features

---

## Features

### Core Features

1. **File Upload & Transcription**
   - Drag-and-drop file upload
   - Multiple format support (audio/video)
   - Automatic transcription using Whisper AI
   - Real-time progress indication

2. **User Interface**
   - Modern, responsive design
   - Beautiful gradient backgrounds
   - Smooth animations and transitions
   - Toast notifications for user feedback

3. **Transcription Management**
   - View transcriptions immediately
   - Copy to clipboard
   - Download as text file
   - Persistent storage in database

4. **User Authentication** (Frontend Mock)
   - Login functionality
   - Account creation
   - Role-based access (Admin/Manager/User)
   - Session management (localStorage)

5. **Admin Dashboard**
   - User session monitoring
   - Statistics overview
   - User management
   - Feedback approval system

### Technical Features

1. **CSRF Protection**: Django CSRF tokens for form submissions
2. **File Validation**: Client-side file type checking
3. **Error Handling**: Comprehensive error messages
4. **Responsive Design**: Works on desktop and mobile devices
5. **Loading States**: Visual feedback during operations

---

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- FFmpeg (for audio/video processing)

### Step 1: Install FFmpeg

**macOS**:
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian)**:
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

**Windows**:
Download from https://ffmpeg.org/download.html

### Step 2: Clone/Setup Project

```bash
cd /Users/sparshsharma/Downloads/Projects/Transcribers
```

### Step 3: Create Virtual Environment (Recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: Installing Whisper and PyTorch may take several minutes due to large file sizes.

### Step 5: Run Database Migrations

```bash
python manage.py migrate
```

### Step 6: Create Superuser (Optional - for Django Admin)

```bash
python manage.py createsuperuser
```

### Step 7: Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

---

## Configuration

### Django Settings (`transcriber/settings.py`)

**Key Settings**:
- `DEBUG = True`: Development mode (set to False in production)
- `SECRET_KEY`: Django secret key (change in production)
- `ALLOWED_HOSTS = []`: Add your domain in production
- `DATABASES`: SQLite3 configuration
- `MEDIA_URL = '/media/'`: URL prefix for media files
- `MEDIA_ROOT = BASE_DIR / "media"`: Directory for uploaded files

**Installed Apps**:
- `django.contrib.admin`
- `django.contrib.auth`
- `django.contrib.contenttypes`
- `django.contrib.sessions`
- `django.contrib.messages`
- `django.contrib.staticfiles`
- `rest_framework`
- `transcription`

**Middleware**:
- Security middleware
- Session middleware
- CSRF protection
- Authentication middleware
- Message middleware

### Whisper Model Configuration

In `transcription/views.py`:
```python
model = whisper.load_model("base")
```

**Available Models** (from smallest to largest):
- `tiny`: Fastest, least accurate
- `base`: Balanced (default)
- `small`: Better accuracy
- `medium`: High accuracy
- `large`: Best accuracy, slowest

**Note**: Larger models require more memory and processing time.

---

## Usage Guide

### For End Users

1. **Access the Application**:
   - Navigate to `http://127.0.0.1:8000/`

2. **Upload a File**:
   - Click the upload area or drag-and-drop a file
   - Supported formats: MP4, AVI, MOV, MP3, WAV
   - Wait for transcription to complete

3. **View Transcription**:
   - Transcript appears automatically after processing
   - Use "Copy" button to copy to clipboard
   - Use "Download" button to save as .txt file

4. **Login** (Optional):
   - Click login link or navigate to `/login/`
   - Use mock credentials or create new account
   - Admin/Manager users are redirected to admin dashboard

### For Administrators

1. **Access Admin Dashboard**:
   - Login with admin credentials
   - Navigate to `/admin/` or get redirected automatically

2. **View Statistics**:
   - Dashboard shows live statistics
   - Cards display key metrics

3. **Manage Sessions**:
   - View all user login sessions
   - Search by name or email
   - Filter by status (Active/Inactive)
   - End active sessions if needed

4. **User Management**:
   - View new users in "New Users" tab
   - View logged-in users in "Logged-in Users" tab
   - Add new users with "Add User" button
   - Select user role (Admin/Manager/User)

5. **Feedback Approval**:
   - Review pending feedback in "Feedback Approval" tab
   - Approve or reject feedback items
   - Approve all pending items at once

---

## Development Details

### Model Loading

The Whisper model is loaded once at module import:
```python
model = whisper.load_model("base")
```

**Performance Consideration**: Model loading happens on server startup, which may take 10-30 seconds depending on the model size.

### File Processing

1. File is received via POST request
2. `Transcription` model instance is created
3. File is saved to `media/uploads/` directory
4. Whisper transcribes the file from disk
5. Transcript is saved to database
6. Response is returned to client

### Error Handling

- **No file uploaded**: Returns 400 error
- **File processing errors**: Caught and handled gracefully
- **Frontend errors**: Displayed via alerts or toast notifications

### Security Considerations

**Current State** (Development):
- CSRF protection enabled
- File uploads stored locally
- No authentication backend (frontend mock only)

**Production Recommendations**:
- Implement proper user authentication
- Add file size limits
- Validate file types server-side
- Add rate limiting
- Use secure file storage (S3, etc.)
- Enable HTTPS
- Set `DEBUG = False`
- Configure `ALLOWED_HOSTS`
- Use environment variables for secrets

---

## File Structure Details

### Backend Files

#### `transcriber/settings.py`
- Django project configuration
- Database settings
- Installed apps
- Middleware configuration
- Media file settings

#### `transcriber/urls.py`
- Root URL configuration
- Includes app URLs
- Serves media files in development

#### `transcription/models.py`
- `Transcription` model definition
- Database schema

#### `transcription/views.py`
- `TranscribeView`: API endpoint for file upload/transcription
- `HomeView`: Renders home page
- `LoginView`: Renders login page
- `CreateAccountView`: Renders registration page
- `AdminView`: Renders admin dashboard

#### `transcription/serializers.py`
- `TranscriptionSerializer`: Serializes Transcription model for API responses

#### `transcription/urls.py`
- URL routing for transcription app
- Maps URLs to views

#### `transcription/admin.py`
- Currently empty (no admin model registration)

### Frontend Files

#### `templates/transcription/index.html`
- Main upload/transcription interface
- ~340 lines of HTML/CSS/JavaScript
- Handles file upload, transcription display, copy/download

#### `templates/transcription/login.html`
- Login page with authentication form
- ~415 lines
- Mock authentication logic

#### `templates/transcription/createAccount.html`
- User registration page
- ~385 lines
- Account creation with validation

#### `templates/transcription/admin.html`
- Comprehensive admin dashboard
- ~2985 lines
- Statistics, session management, user management, feedback approval

### Database Files

#### `migrations/0001_initial.py`
- Creates `Transcription` model
- Fields: id, file, transcript, created_at

#### `migrations/0002_transcription_url.py`
- Adds `url` field to `Transcription` model

---

## Additional Notes

### Whisper Model Performance

- **Base Model**: Good balance of speed and accuracy
- **Processing Time**: Varies by file length (typically 1-5x real-time)
- **Memory Usage**: Base model uses ~1GB RAM
- **GPU Support**: PyTorch automatically uses GPU if available

### File Storage

- Uploaded files stored in `media/uploads/`
- Files are not automatically deleted (consider cleanup job)
- Database stores file paths, not file contents

### Current Limitations

1. **Authentication**: Frontend-only mock, no backend validation
2. **File Management**: No automatic cleanup of old files
3. **Error Recovery**: Limited error handling for transcription failures
4. **Scalability**: Single-threaded processing (consider Celery for production)
5. **Admin Features**: Dashboard uses mock data, not connected to real backend

### Future Enhancements

1. Implement proper Django authentication
2. Add user profiles and transcription history
3. Implement file cleanup jobs
4. Add transcription queue system (Celery)
5. Connect admin dashboard to real backend data
6. Add email notifications
7. Implement file size limits
8. Add transcription editing capabilities
9. Support for multiple languages
10. Add transcription export formats (SRT, VTT)

---

## Troubleshooting

### Common Issues

1. **Whisper Model Not Loading**:
   - Ensure PyTorch is installed correctly
   - Check available disk space (models are large)
   - Verify internet connection (first-time download)

2. **File Upload Fails**:
   - Check file size limits
   - Verify file format is supported
   - Check `media/uploads/` directory permissions

3. **Transcription Takes Too Long**:
   - Use smaller Whisper model (`tiny` or `base`)
   - Consider using GPU acceleration
   - Check server resources

4. **Admin Dashboard Shows No Data**:
   - Currently uses mock data
   - No backend integration yet

5. **CSRF Token Errors**:
   - Ensure CSRF token is included in forms
   - Check `settings.py` middleware configuration

---

## License & Credits

- **Django**: https://www.djangoproject.com/
- **Django REST Framework**: https://www.django-rest-framework.org/
- **OpenAI Whisper**: https://github.com/openai/whisper
- **PyTorch**: https://pytorch.org/

---

## Contact & Support

For issues, questions, or contributions, please refer to the project repository or contact the development team.

---

**Document Version**: 1.0  
**Last Updated**: January 2025  
**Project Status**: Development/Production Ready (with noted limitations)

