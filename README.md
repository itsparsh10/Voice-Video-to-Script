# 🎬 Transcribers - AI-Powered Audio/Video Transcription Platform

<div align="center">

![Transcribers Interface](media/tmp/voice&videotoscript.png)

**Transform your audio and video files into accurate text transcriptions with cutting-edge AI technology**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2.6-green.svg)](https://www.djangoproject.com/)
[![Whisper AI](https://img.shields.io/badge/Whisper-AI-orange.svg)](https://github.com/openai/whisper)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

---

## 📋 Table of Contents

- [✨ Overview](#-overview)
- [🌟 Features](#-features)
- [🖼️ Project Preview](#️-project-preview)
- [🛠️ Technology Stack](#️-technology-stack)
- [📦 Installation & Setup](#-installation--setup)
- [🚀 Quick Start](#-quick-start)
- [📁 Project Structure](#-project-structure)
- [🎯 Core Functionality](#-core-functionality)
- [🔌 API Endpoints](#-api-endpoints)
- [💻 Usage Guide](#-usage-guide)
- [🏗️ Architecture](#️-architecture)
- [📊 Database Schema](#-database-schema)
- [🎨 Frontend Pages](#-frontend-pages)
- [⚙️ Configuration](#️-configuration)
- [🔒 Security & Best Practices](#-security--best-practices)
- [🐛 Troubleshooting](#-troubleshooting)
- [🚧 Future Enhancements](#-future-enhancements)
- [📚 Additional Documentation](#-additional-documentation)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

---

## ✨ Overview

**Transcribers** is a modern, full-stack web application built with Django that leverages OpenAI's Whisper AI model to provide accurate, real-time transcription services for audio and video files. Whether you're a content creator, journalist, researcher, or business professional, Transcribers makes it effortless to convert your media files into searchable, editable text.

### 🎯 Key Capabilities

- **🎥 Multi-Format Support**: Upload and transcribe MP4, AVI, MOV, MP3, and WAV files
- **🤖 AI-Powered Transcription**: Powered by OpenAI's Whisper model for high accuracy
- **📋 Instant Results**: Get transcriptions in real-time with a beautiful, intuitive interface
- **💾 Export Options**: Copy to clipboard or download as text files
- **👤 User Management**: Complete authentication system with role-based access
- **📊 Admin Dashboard**: Comprehensive admin panel for managing users and sessions
- **🎨 Modern UI**: Beautiful gradient design with smooth animations and responsive layout

---

## 🌟 Features

### 🎬 Core Transcription Features

- ✅ **Drag & Drop Upload**: Intuitive file upload with drag-and-drop support
- ✅ **Multiple Format Support**: MP4, AVI, MOV, MP3, WAV
- ✅ **Real-Time Processing**: Live progress indicators during transcription
- ✅ **High Accuracy**: Powered by OpenAI Whisper AI model
- ✅ **Copy to Clipboard**: One-click copy functionality
- ✅ **Download Transcripts**: Export transcriptions as `.txt` files
- ✅ **Persistent Storage**: All transcriptions saved to database

### 👥 User Management Features

- ✅ **User Authentication**: Secure login and registration system
- ✅ **Role-Based Access**: Admin, Manager, and User roles
- ✅ **Session Management**: Track and manage user sessions
- ✅ **Account Creation**: Simple signup process with validation

### 📊 Admin Dashboard Features

- ✅ **Live Statistics**: Real-time dashboard with key metrics
- ✅ **User Session Monitoring**: View and manage active sessions
- ✅ **User Management**: Add, view, and manage users
- ✅ **Search & Filter**: Advanced search and filtering capabilities
- ✅ **Feedback Approval**: Review and approve user feedback
- ✅ **Auto-Refresh**: Automatic dashboard updates

### 🎨 User Interface Features

- ✅ **Modern Design**: Beautiful gradient backgrounds with animations
- ✅ **Responsive Layout**: Works seamlessly on desktop and mobile
- ✅ **Toast Notifications**: User-friendly feedback messages
- ✅ **Loading States**: Visual indicators during processing
- ✅ **Error Handling**: Comprehensive error messages and recovery

---

## 🖼️ Project Preview

The application features a clean, modern interface with two main sections:

1. **📤 Upload Section**: Drag-and-drop area for file uploads with format indicators
2. **📄 Results Section**: Display area for transcriptions with copy and download options

The interface uses a beautiful gradient background transitioning from purple-blue to peach-yellow, creating a professional and inviting user experience.

---

## 🛠️ Technology Stack

### Backend

| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.8+ | Core programming language |
| **Django** | 5.2.6 | Web framework |
| **Django REST Framework** | 3.16.1 | API development |
| **OpenAI Whisper** | 20250625 | AI transcription model |
| **PyTorch** | 2.8.0 | Deep learning framework |
| **FFmpeg** | Latest | Audio/video processing |
| **SQLite3** | Built-in | Database (development) |

### Frontend

| Technology | Purpose |
|------------|---------|
| **HTML5** | Structure |
| **CSS3** | Styling with modern gradients |
| **JavaScript (ES6+)** | Interactivity and API calls |
| **Django Templates** | Server-side rendering |

### Dependencies

- `numpy` - Numerical computing
- `ffmpeg-python` - Audio/video processing
- `python-magic` - File type detection
- `tiktoken` - Tokenization for Whisper

---

## 📦 Installation & Setup

### Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8 or higher**
- **pip** (Python package manager)
- **FFmpeg** (for audio/video processing)

### Step 1: Install FFmpeg

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

**Windows:**
Download from [FFmpeg Official Website](https://ffmpeg.org/download.html)

### Step 2: Clone the Repository

```bash
git clone <repository-url>
cd Transcribers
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

> ⚠️ **Note**: Installing Whisper and PyTorch may take several minutes due to large file sizes (approximately 1-2 GB).

### Step 5: Run Database Migrations

```bash
python manage.py migrate
```

### Step 6: Create Superuser (Optional)

For Django admin access:

```bash
python manage.py createsuperuser
```

### Step 7: Start Development Server

```bash
python manage.py runserver
```

The application will be available at **`http://127.0.0.1:8000/`**

---

## 🚀 Quick Start

1. **Start the server**:
   ```bash
   python manage.py runserver
   ```

2. **Open your browser** and navigate to `http://127.0.0.1:8000/`

3. **Upload a file**:
   - Click the upload area or drag-and-drop an audio/video file
   - Supported formats: MP4, AVI, MOV, MP3, WAV

4. **Get transcription**:
   - Wait for processing (typically 1-5x the file length)
   - View the transcription result
   - Copy or download the transcript

5. **Login** (Optional):
   - Navigate to `/login/` for authentication
   - Use mock credentials or create a new account
   - Admin users are redirected to the dashboard

---

## 📁 Project Structure

```
Transcribers/
├── manage.py                 # Django management script
├── db.sqlite3                # SQLite database
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── PROJECT_DOCUMENTATION.md  # Detailed documentation
│
├── transcriber/              # Main Django project directory
│   ├── __init__.py
│   ├── settings.py          # Django settings & configuration
│   ├── urls.py              # Root URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
│
├── transcription/           # Main application
│   ├── __init__.py
│   ├── models.py            # Database models (Transcription)
│   ├── views.py             # View logic & API endpoints
│   ├── urls.py              # App URL routing
│   ├── serializers.py       # DRF serializers
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App configuration
│   ├── tests.py             # Test cases
│   │
│   ├── migrations/          # Database migrations
│   │   ├── 0001_initial.py
│   │   └── 0002_transcription_url.py
│   │
│   └── templates/           # HTML templates
│       └── transcription/
│           ├── index.html        # Home/upload page
│           ├── login.html         # Login page
│           ├── createAccount.html # Registration page
│           └── admin.html        # Admin dashboard
│
└── media/                    # Media files storage
    ├── uploads/             # Uploaded audio/video files
    └── tmp/                 # Temporary files
```

---

## 🎯 Core Functionality

### Transcription Process

1. **File Upload**: User selects or drags a file into the upload area
2. **File Validation**: Client-side validation checks file type and format
3. **Server Processing**: 
   - File is received via POST request
   - `Transcription` model instance is created
   - File is saved to `media/uploads/` directory
4. **AI Transcription**: 
   - Whisper model processes the file
   - Audio/video is converted to text
   - Transcript is generated
5. **Storage**: Transcript is saved to database
6. **Response**: JSON response with transcript sent to frontend
7. **Display**: Frontend displays the transcription result

### Whisper Model Configuration

The application uses the **"base"** Whisper model by default, which provides a good balance between speed and accuracy.

**Available Models** (from fastest to most accurate):
- `tiny` - Fastest, least accurate (~39M parameters)
- `base` - Balanced (default) (~74M parameters)
- `small` - Better accuracy (~244M parameters)
- `medium` - High accuracy (~769M parameters)
- `large` - Best accuracy, slowest (~1550M parameters)

To change the model, edit `transcription/views.py`:
```python
model = whisper.load_model("small")  # Change "base" to your preferred model
```

---

## 🔌 API Endpoints

### REST API

#### Upload and Transcribe

**Endpoint**: `POST /api/transcription/upload/`

**Content-Type**: `multipart/form-data`

**Request Body**:
```javascript
FormData {
  file: <File object>
}
```

**Success Response** (201 Created):
```json
{
  "id": 1,
  "file": "/media/uploads/audio.mp3",
  "transcript": "Transcribed text here...",
  "url": null,
  "created_at": "2025-01-15T10:30:00Z"
}
```

**Error Response** (400 Bad Request):
```json
{
  "error": "No file uploaded"
}
```

### URL Routes

| Route | View | Description |
|-------|------|-------------|
| `/` | `HomeView` | Main upload/transcription page |
| `/login/` | `LoginView` | User login page |
| `/create-account/` | `CreateAccountView` | User registration page |
| `/admin/` | `AdminView` | Admin dashboard |
| `/api/transcription/upload/` | `TranscribeView` | API endpoint for transcription |

---

## 💻 Usage Guide

### For End Users

#### Uploading and Transcribing Files

1. Navigate to the home page (`/`)
2. Click the upload area or drag-and-drop a file
3. Wait for the transcription to complete (progress indicator will show)
4. View the transcription result in the results section
5. Use the **Copy** button to copy to clipboard
6. Use the **Download** button to save as a `.txt` file

#### Creating an Account

1. Navigate to `/create-account/`
2. Fill in your details:
   - Full Name
   - Email Address
   - Password (minimum 6 characters)
   - Confirm Password
3. Click "Create Account"
4. You'll be redirected to the login page

#### Logging In

1. Navigate to `/login/`
2. Enter your email and password
3. Optionally check "Keep me signed in"
4. Click "Sign In"
5. You'll be redirected based on your role:
   - **Admin/Manager** → Admin Dashboard
   - **User** → Home Page

**Mock Credentials** (for testing):
- Admin: `admin@example.com` / `admin123`
- Manager: `manager@example.com` / `manager123`
- User: `user@example.com` / `user123`

### For Administrators

#### Accessing the Admin Dashboard

1. Login with admin credentials
2. You'll be automatically redirected to `/admin/`

#### Dashboard Features

- **Statistics Cards**: View live metrics including:
  - Live Users
  - Total Users
  - Pending Questions
  - Today's Logins
  - Total Sessions

- **User Sessions Table**: 
  - View all user login sessions
  - Search by name or email
  - Filter by status (All/Active/Inactive)
  - End active sessions
  - View session duration and last activity

- **User Management**:
  - View new users in "New Users" tab
  - View logged-in users in "Logged-in Users" tab
  - Add new users with role selection (Admin/Manager/User)

- **Feedback Approval**:
  - Review pending feedback in "Feedback Approval" tab
  - Approve or reject feedback items
  - Approve all pending items at once

---

## 🏗️ Architecture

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

## 📊 Database Schema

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
- `url`: Optional URL field (for future URL-based transcription)
- `created_at`: Automatically set when record is created

**Database**: SQLite3 (`db.sqlite3`) - Suitable for development. For production, consider PostgreSQL or MySQL.

---

## 🎨 Frontend Pages

### 1. Home Page (`index.html`)

**Route**: `/`

**Features**:
- Beautiful gradient background with animations
- Drag-and-drop file upload interface
- Supported format indicators (MP4, AVI, MOV, MP3, WAV)
- Real-time loading indicator
- Transcription result display
- Copy to clipboard functionality
- Download transcript as `.txt` file
- Toast notifications for user feedback

**Key JavaScript Functions**:
- `uploadAndTranscribe(file)`: Handles file upload and transcription
- `downloadTranscriptAsTxt()`: Downloads transcript as text file
- `copyTranscriptToClipboard()`: Copies transcript to clipboard

### 2. Login Page (`login.html`)

**Route**: `/login/`

**Features**:
- Email and password authentication
- Password visibility toggle
- "Keep me signed in" checkbox
- Google OAuth button (UI only)
- Link to create account page
- Mock authentication using localStorage
- Role-based redirection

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

### 4. Admin Dashboard (`admin.html`)

**Route**: `/admin/`

**Features**:
- Dashboard statistics cards
- User Login Sessions table
- Search functionality
- Status filtering
- Pagination
- Tabs for different views
- Add User modal
- Auto-refresh functionality
- Logout and Home navigation

---

## ⚙️ Configuration

### Django Settings

Key settings in `transcriber/settings.py`:

```python
DEBUG = True  # Set to False in production
SECRET_KEY = 'your-secret-key'  # Change in production
ALLOWED_HOSTS = []  # Add your domain in production
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / "media"
```

### Whisper Model Configuration

To change the Whisper model, edit `transcription/views.py`:

```python
# Available options: "tiny", "base", "small", "medium", "large"
model = whisper.load_model("base")
```

**Model Comparison**:

| Model | Size | Speed | Accuracy | Memory |
|-------|------|-------|----------|--------|
| tiny | 39M | Fastest | Lower | ~1GB |
| base | 74M | Fast | Good | ~1GB |
| small | 244M | Medium | Better | ~2GB |
| medium | 769M | Slow | High | ~5GB |
| large | 1550M | Slowest | Best | ~10GB |

---

## 🔒 Security & Best Practices

### Current Security Features

- ✅ CSRF Protection enabled
- ✅ Django security middleware
- ✅ File upload validation
- ✅ SQL injection protection (Django ORM)

### Production Recommendations

Before deploying to production:

1. **Set `DEBUG = False`** in settings.py
2. **Change `SECRET_KEY`** to a secure random value
3. **Configure `ALLOWED_HOSTS`** with your domain
4. **Implement proper authentication** (currently frontend mock)
5. **Add file size limits** to prevent abuse
6. **Validate file types server-side**
7. **Add rate limiting** to prevent spam
8. **Use secure file storage** (AWS S3, etc.)
9. **Enable HTTPS** for all connections
10. **Use environment variables** for secrets
11. **Set up proper database** (PostgreSQL/MySQL)
12. **Implement logging** and monitoring
13. **Add backup strategy** for database and files

### Environment Variables

Create a `.env` file for sensitive configuration:

```env
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@localhost/dbname
```

---

## 🐛 Troubleshooting

### Common Issues and Solutions

#### 1. Whisper Model Not Loading

**Problem**: Model fails to load on startup

**Solutions**:
- Ensure PyTorch is installed correctly: `pip install torch`
- Check available disk space (models are large, 1-10GB)
- Verify internet connection (first-time download)
- Try a smaller model first (`tiny` or `base`)

#### 2. File Upload Fails

**Problem**: Files not uploading or processing

**Solutions**:
- Check file size limits (consider adding limits)
- Verify file format is supported (MP4, AVI, MOV, MP3, WAV)
- Check `media/uploads/` directory permissions
- Ensure FFmpeg is installed and accessible

#### 3. Transcription Takes Too Long

**Problem**: Processing is very slow

**Solutions**:
- Use a smaller Whisper model (`tiny` or `base`)
- Consider using GPU acceleration (if available)
- Check server CPU and memory resources
- For production, consider using Celery for async processing

#### 4. CSRF Token Errors

**Problem**: Forms fail with CSRF errors

**Solutions**:
- Ensure CSRF token is included in forms
- Check `settings.py` middleware configuration
- Verify CSRF middleware is enabled

#### 5. Admin Dashboard Shows No Data

**Problem**: Dashboard appears empty

**Solutions**:
- Currently uses mock data (expected behavior)
- No backend integration yet (see Future Enhancements)
- Check browser console for JavaScript errors

#### 6. FFmpeg Not Found

**Problem**: Audio/video processing fails

**Solutions**:
- Install FFmpeg: `brew install ffmpeg` (macOS) or `apt-get install ffmpeg` (Linux)
- Verify installation: `ffmpeg -version`
- Add FFmpeg to system PATH if needed

---

## 🚧 Future Enhancements

### Planned Features

- [ ] **Proper Django Authentication**: Replace frontend mock with backend auth
- [ ] **User Profiles**: User-specific transcription history
- [ ] **File Management**: Automatic cleanup of old files
- [ ] **Transcription Queue**: Celery-based async processing
- [ ] **Real Admin Backend**: Connect dashboard to actual database
- [ ] **Email Notifications**: Send transcription completion emails
- [ ] **File Size Limits**: Configurable upload limits
- [ ] **Transcription Editing**: Edit and save transcriptions
- [ ] **Multiple Languages**: Language selection for transcription
- [ ] **Export Formats**: Support for SRT, VTT subtitle formats
- [ ] **Batch Processing**: Upload and transcribe multiple files
- [ ] **API Authentication**: Token-based API access
- [ ] **Webhooks**: Notify external services on completion
- [ ] **Analytics**: Usage statistics and reporting
- [ ] **Dark Mode**: Theme switching support

---

## 📚 Additional Documentation

For detailed technical documentation, see [PROJECT_DOCUMENTATION.md](./PROJECT_DOCUMENTATION.md)

The detailed documentation includes:
- Complete architecture diagrams
- Detailed API documentation
- Frontend component breakdown
- Development guidelines
- Performance optimization tips
- Deployment guides

---

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 Python style guide
- Write clear commit messages
- Add tests for new features
- Update documentation as needed
- Ensure all tests pass before submitting

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 Acknowledgments

- **OpenAI** for the amazing Whisper AI model
- **Django** team for the excellent web framework
- **PyTorch** for the deep learning framework
- All open-source contributors and libraries used in this project

---

## 📞 Support & Contact

For issues, questions, or suggestions:

- Open an issue on GitHub
- Contact the development team
- Check the documentation for detailed guides

---

<div align="center">

**Made with ❤️ using Django and OpenAI Whisper**

⭐ Star this repo if you find it helpful!

</div>

---

**Last Updated**: January 2025  
**Version**: 1.0.0  
**Status**: Development/Production Ready (with noted limitations)
