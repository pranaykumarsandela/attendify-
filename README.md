# 📷 Attendify — AI-Powered Face Recognition Attendance System (FRAS)

<div align="center">

![Attendify Banner](https://img.shields.io/badge/Attendify-FRAS%20v2.0-06B6D4?style=for-the-badge&logo=shield&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Face-00FFFF?style=for-the-badge&logo=ultralytics&logoColor=black)
![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-v4-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-pgvector-336791?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)

<p align="center">
  <strong>An enterprise-grade, contactless, automated attendance tracking ecosystem powered by deep learning facial recognition, high-dimensional vector search, real-time WebSockets, and automated multi-channel parent-student notifications.</strong>
</p>

[Key Features](#-key-features) •
[System Architecture](#-system-architecture) •
[AI Pipeline](#-deep-learning--biometric-pipeline) •
[Role Portals](#-role-based-dashboards) •
[Quick Start](#-quick-start-guide) •
[API Reference](#-api-endpoints) •
[Production Deployment](#-production-deployment)

</div>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Deep Learning & Biometric Pipeline](#-deep-learning--biometric-pipeline)
- [Two-Step Verification Lifecycle](#-two-step-attendance-verification-lifecycle)
- [Role-Based Dashboards](#-role-based-dashboards)
- [Project Directory Structure](#-project-directory-structure)
- [Database Schema & Vector Store](#-database-schema--vector-store)
- [Quick Start Guide](#-quick-start-guide)
  - [Prerequisites](#prerequisites)
  - [1. Clone & Configure Environment](#1-clone--configure-environment)
  - [2. Database Setup (Docker pgvector)](#2-database-setup-docker-pgvector)
  - [3. Backend Setup](#3-backend-setup)
  - [4. Frontend Setup](#4-frontend-setup)
  - [5. Default Credentials](#5-default-credentials)
- [Environment Variables](#-environment-variables)
- [API Endpoints](#-api-endpoints)
- [Production Deployment](#-production-deployment)
- [Troubleshooting & FAQs](#-troubleshooting--faqs)
- [License & Acknowledgements](#-license--acknowledgements)

---

## 🌟 Overview

Traditional attendance management methods—such as calling out roll numbers, circulating physical paper sign-in sheets, or swiping RFID smart cards—suffer from substantial human error, instructional time loss (10–15 minutes per lecture), buddy punching, and proxy attendance.

**Attendify (FRAS)** is an autonomous, end-to-end Computer Vision platform engineered to replace legacy workflows. Powered by **YOLOv8-Face** for precision face detection and **FaceNet (InceptionResnetV1)** for 512-dimensional vector embedding extraction, Attendify performs sub-millisecond identity verification across thousands of enrolled students using **FAISS** in-memory indexing paired with persistent **PostgreSQL pgvector** storage.

Attendify delivers full-duplex **WebSocket video streaming (30 FPS)**, an anti-spoofing liveness verification filter, a two-step incoming/outgoing classroom session duration validator, four specialized dashboards (Student, Parent, Faculty, and Head of Department), and automated email/WhatsApp alerts dispatched via Google Apps Script and Twilio.

---

## 🚀 Key Features

- **⚡ Real-Time Face Detection & Recognition**: YOLOv8-Face detection combined with FaceNet 512-D deep feature embeddings running at 30 FPS over full-duplex WebSockets.
- **🛡️ Anti-Spoofing & Liveness Validation**: Texture variance and Laplacian dispersion filters prevent spoofing from printed photos, smartphone screens, and static images.
- **⏱️ Two-Step Classroom Session Verification**: Prevents "scan-and-run" bunking. Students must complete an initial incoming check-in (`partial`) and an outgoing validation (`present`) once the configurable class duration (e.g., 45 mins) has elapsed.
- **🔍 Sub-Millisecond Search (FAISS + pgvector)**: In-memory cosine similarity search via `IndexFlatIP` combined with persistent relational vector storage in PostgreSQL.
- **📸 5-Angle Biometric Enrollment Studio**: Built-in HOD registration suite capturing 5 diverse head pose angles with automated quality scoring (blurriness, luminance, bounding box scale).
- **📊 4 Specialized Role Portals**:
  - **Student**: Subject-wise percentage tracking, color-coded health badges (Green $\ge 75\%$, Amber $60\text{--}74\%$, Red $<60\%$), and monthly calendar heatmaps.
  - **Parent**: Dedicated ward tracking, monthly attendance trend charts powered by Recharts, and alert histories.
  - **Faculty**: Live camera feed with bounding boxes, real-time roll updates via WebSockets, At-Risk student tracking, and one-click "End Session & Alert" absent students.
  - **HOD / Admin**: Department analytics, biometric student onboarding, faculty provisioning, subject allocation, directory editors, and bulk warning dispatchers.
- **📧 Multi-Channel Automated Alerting**: Instant HTML notifications to students and parents for unexcused absences and attendance shortages below the mandatory 75% threshold via Google Apps Script webhooks and Twilio WhatsApp.
- **🐳 Enterprise-Ready Containerization**: Fully decoupled, production-tested Docker Compose orchestration with Nginx reverse proxy, SSL termination, and cloud-native ASGI architecture.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    subgraph Client ["Client Layer (React 19 + Vite + Tailwind v4)"]
        UI_HOD["🏛️ HOD Portal<br/>Biometric Studio & Admin"]
        UI_FAC["👨‍🏫 Faculty Portal<br/>Webcam Stream & Live Roll"]
        UI_STU["🎓 Student Portal<br/>Attendance & Calendar"]
        UI_PAR["👨‍👩‍👧 Parent Portal<br/>Analytics & Trends"]
    end

    subgraph Gateway ["Reverse Proxy & Network"]
        NGINX["Nginx Reverse Proxy<br/>SSL / TLS Termination"]
    end

    subgraph Backend ["Application Backend (FastAPI + Python 3.11)"]
        WS_SRV["WebSocket Engine<br/>/api/camera/stream (30 FPS)"]
        REST_API["FastAPI REST Routers<br/>Auth • Students • Admin • Alerts"]
        NOTIFIER["Connection Manager<br/>WebSocket Event Broadcaster"]
    end

    subgraph AI ["Deep Learning Inference Engine"]
        YOLO["Ultralytics YOLOv8-Face<br/>Face Localization & Bounding Boxes"]
        LIVENESS["Liveness Analyzer<br/>Texture Variance & Anti-Spoof"]
        FACENET["FaceNet InceptionResnetV1<br/>512-D L2 Normalized Embeddings"]
        FAISS["FAISS In-Memory Index<br/>IndexFlatIP (Cosine Similarity)"]
    end

    subgraph Storage ["Persistence & Cache"]
        PG[("PostgreSQL 16 + pgvector<br/>Students • Attendance • Embeddings")]
        REDIS[("Redis 7<br/>Session Cache & Queues")]
    end

    subgraph External ["Notification Services"]
        GAS["Google Apps Script<br/>Transactional HTML Emails"]
        TWILIO["Twilio API<br/>WhatsApp Parent Alerts"]
    end

    Client <-->|HTTPS / WSS| NGINX
    NGINX <--> REST_API
    NGINX <--> WS_SRV

    WS_SRV --> YOLO
    YOLO --> LIVENESS
    LIVENESS --> FACENET
    FACENET --> FAISS

    REST_API <--> PG
    REST_API <--> REDIS
    WS_SRV --> PG
    NOTIFIER -->|Live Events| UI_FAC

    REST_API --> GAS
    REST_API --> TWILIO
```

---

## 🧠 Deep Learning & Biometric Pipeline

```mermaid
flowchart LR
    A["Raw Video Frame<br/>(640x480 BGR)"] --> B["YOLOv8-Face Detection<br/>(Conf >= 0.40, IoU 0.40)"]
    B --> C["Face Normalization<br/>(Padding + 160x160 Resize)"]
    C --> D{"Liveness Check<br/>(Texture std > 15)"}
    D -- Spoof --> E["Flag as Spoof<br/>(Alert UI)"]
    D -- Live --> F["FaceNet (InceptionResnetV1)<br/>512-D Vector Extraction"]
    F --> G["L2 Normalization<br/>(||v|| = 1.0)"]
    G --> H["FAISS IndexFlatIP Search<br/>(Cosine Score >= 0.65)"]
    H -- Matched --> I["Roll Number Identified<br/>Update Attendance State"]
    H -- Score < 0.65 --> J["Mark Unknown"]
```

1. **Face Localization (YOLOv8-Face)**: Frames received from the client webcam or RTSP camera stream are processed by an optimized `yolov8n-face.pt` network. Faces under $60 \times 60$ pixels are discarded, and an adaptive 20px padding is applied to preserve ear-to-chin spatial context.
2. **Anti-Spoofing / Liveness Verification**: The cropped face undergoes grayscale texture variance analysis. Static photo printouts and digital displays exhibiting low spatial frequency variance ($\sigma \le 15$) are detected and flagged.
3. **Deep Feature Extraction (FaceNet)**: The facial patch is normalized to $[-1, 1]$ and passed through `InceptionResnetV1` (pre-trained on the VGGFace2 dataset) to extract a 512-dimensional vector representation.
4. **L2 Vector Normalization**: Embeddings are projected onto a unit hypersphere ($\|v\|_2 = 1$), converting Euclidean distance comparisons directly into inner dot product cosine similarity.
5. **Sub-Millisecond Search (FAISS IndexFlatIP)**: In-memory FAISS searches query vectors against the enrolled database in $< 2\text{ ms}$, enforcing a strict similarity threshold ($\ge 0.65$) to eliminate false positives.

---

## ⏱️ Two-Step Attendance Verification Lifecycle

To prevent proxy attendance and classroom desertion, Attendify implements a state-machine based two-phase verification model:

```mermaid
stateDiagram-v2
    [*] --> Unmarked: Student enters classroom
    Unmarked --> Partial: First face recognition scan (Incoming)
    note right of Partial
        Status: 'partial' (Yellow in Faculty UI)
        Timestamp: marked_at recorded
        Duration Timer initiated
    end note

    Partial --> Partial: Scanned before class duration elapsed (Ignored)
    
    Partial --> Present: Second scan after duration elapsed (Outgoing)
    note right of Present
        Status: 'present' (Green in Faculty UI)
        Timestamp: outgoing_at recorded
        Requirement satisfied!
    end note

    Partial --> AlertSent: Teacher clicks 'End Session & Alert' (Duration not satisfied)
    Unmarked --> AlertSent: Teacher clicks 'End Session & Alert' (Never scanned)
    
    note right of AlertSent
        Status: 'absent'
        Automated warning emails & WhatsApp dispatched
    end note

    Present --> [*]
    AlertSent --> [*]
```

- **Phase 1 (Incoming Check-in)**: The student's face is captured as they enter class. A record is inserted with `status = 'partial'` and `marked_at = now()`. The faculty dashboard highlights the student in **Yellow**.
- **Phase 2 (Classroom Duration Enforcement)**: The faculty member specifies the lecture duration (e.g., 45 minutes). Intermediate detections within the class period refresh the student's `outgoing_at` buffer.
- **Phase 3 (Outgoing Validation / Completion)**: Once the elapsed time between `marked_at` and `outgoing_at` satisfies the class duration, the student's status transitions to `present` (**Green** badge).
- **Phase 4 (Session Finalization)**: When the instructor clicks **"End Session & Alert"**, all unmarked students are registered as `absent`, and automated absence notifications with student names and roll numbers are pushed to parents and students.

---

## 🖥️ Role-Based Dashboards

| Role | Access Level | Primary Capabilities |
| :--- | :--- | :--- |
| **🎓 Student** | Read-Only | • Real-time attendance percentage per enrolled subject<br/>• Color-coded statutory status: Green ($\ge 75\%$), Amber ($60\text{--}74\%$), Red ($< 60\%$ Risk)<br/>• Interactive monthly attendance calendar heatmap<br/>• Personal alert history and notifications |
| **👨‍👩‍👧 Parent** | Read-Only | • Child attendance summary & overall percentage<br/>• Monthly trend analytical charts powered by Recharts<br/>• Absence warnings, shortage alerts, and direct teacher notifications |
| **👨‍🏫 Faculty** | Operational | • Live camera feed with 30 FPS bounding box and confidence overlay<br/>• Real-time attendance roll updated dynamically via WebSockets<br/>• Configurable session timer (15, 30, 45, 60 minutes)<br/>• "At-Risk" filter identifying students below the 75% cutoff<br/>• Single-click **"End Session & Alert"** absent students |
| **🏛️ HOD (Admin)** | Administrative | • Department-wide attendance statistics and student breakdown<br/>• **Biometric Registration Studio**: 5-angle face capture with quality scoring<br/>• Faculty account creation & subject allocation<br/>• Student & Faculty directory management (search, edit, delete)<br/>• **Bulk Low-Attendance Dispatcher**: Sends warning emails to all students $< 75\%$<br/>• Database wipe and attendance reset utilities |

---

## 📁 Project Directory Structure

```plaintext
attendify/
├── backend/                        # FastAPI Backend Application
│   ├── data/
│   │   ├── embeddings/             # Persistent FAISS binary index (index.faiss)
│   │   └── ultralytics/            # YOLO weights & model caches
│   ├── routers/
│   │   ├── admin.py                # Student/Faculty CRUD, reset endpoints, HOD tools
│   │   ├── alerts.py               # Session finalization, bulk warnings, parent alerts
│   │   ├── attendance.py           # Attendance marking, calendar endpoints, rolls
│   │   ├── auth.py                 # JWT authentication, role resolution, password change
│   │   ├── registration.py         # 5-pose face registration, quality assessment
│   │   ├── students.py             # Student records, subject attendance computations
│   │   └── subjects.py             # Subject listings and faculty mappings
│   ├── services/
│   │   ├── camera.py               # RTSP / OpenCV webcam background capture worker
│   │   ├── email_sender.py         # Google Apps Script transactional email client
│   │   ├── face_engine.py          # YOLOv8-Face + FaceNet + FAISS pipeline
│   │   ├── notifier.py             # WebSocket ConnectionManager broadcaster
│   │   ├── recognizer.py           # In-memory FAISS helper & threshold manager
│   │   └── whatsapp_sender.py      # Twilio WhatsApp messaging integration
│   ├── config.py                   # JWT secrets, token algorithms, expiry settings
│   ├── database.py                 # Async SQLAlchemy engine (Neon / PostgreSQL)
│   ├── Dockerfile                  # HuggingFace / Standard Dockerfile
│   ├── Dockerfile.prod             # Production ASGI multi-stage Docker build
│   ├── main.py                     # FastAPI entrypoint & WebSocket camera handler
│   ├── models.py                   # SQLAlchemy ORM models (pgvector integration)
│   ├── requirements.txt            # Python dependencies (PyTorch CPU/CUDA, FAISS, etc.)
│   ├── schemas.py                  # Pydantic request/response validation schemas
│   └── seed.py                     # Database seeder (Default HOD initialization)
├── frontend/                       # React 19 + Vite Application
│   ├── src/
│   │   ├── api/
│   │   │   └── client.js           # Axios HTTP client with JWT interceptors
│   │   ├── components/
│   │   │   ├── AttendanceCalendar.jsx # Interactive monthly calendar heatmap
│   │   │   ├── AttendanceTable.jsx    # Real-time student attendance table
│   │   │   ├── CameraFeed.jsx         # Canvas overlay & live video streaming
│   │   │   ├── ChangePasswordModal.jsx# Universal password management modal
│   │   │   └── SubjectCard.jsx        # Subject percentage card with status indicators
│   │   ├── hooks/
│   │   │   ├── useAttendance.js       # React query & attendance hooks
│   │   │   └── useWebSocket.js        # Full-duplex WebSocket client hook
│   │   ├── pages/
│   │   │   ├── ForgotPassword.jsx     # Password recovery interface
│   │   │   ├── HODDashboard.jsx       # Department overview & bulk operations
│   │   │   ├── Landing.jsx            # Project landing showcase
│   │   │   ├── Login.jsx              # Unified multi-role portal authentication
│   │   │   ├── ParentDashboard.jsx    # Ward tracking & Recharts attendance trends
│   │   │   ├── Register.jsx           # 5-Angle Biometric Studio & Admin Manager
│   │   │   ├── ResetPassword.jsx      # Password reset confirmation
│   │   │   ├── StudentDashboard.jsx   # Subject metrics & monthly calendars
│   │   │   └── TeacherDashboard.jsx   # Live camera attendance roll & alert triggers
│   │   ├── App.jsx                 # Routing configuration & navigation shell
│   │   └── main.jsx                # Application root mount
│   ├── package.json                # Frontend package dependencies (React 19, Tailwind v4)
│   ├── vite.config.js              # Vite configuration
│   └── vercel.json                 # Vercel SPA routing deployment configuration
├── nginx/
│   └── nginx.conf                  # Production reverse proxy configuration
├── DEPLOYMENT.md                   # VPS & Bare-metal deployment runbook
├── docker-compose.prod.yml         # Full multi-container production stack
└── README.md                       # Comprehensive documentation
```

---

## 🗄️ Database Schema & Vector Store

Attendify stores application state in **PostgreSQL** using the **pgvector** extension for persistent vector storage alongside relational integrity:

```mermaid
erDiagram
    students ||--o{ face_embeddings : "has"
    students ||--o{ attendance : "has"
    students ||--o{ alerts : "receives"
    subjects ||--o{ attendance : "logs"

    students {
        string roll_no PK
        string name
        int semester
        string section
        string branch
        string student_email
        string student_phone
        string parent_email
        string parent_phone
        string parent_name
        string password_hash
        boolean face_registered
        int faiss_index
        datetime created_at
    }

    face_embeddings {
        int id PK
        string roll_no FK
        vector_512 embedding
        float quality_score
    }

    subjects {
        int id PK
        string name
        string code
        string faculty_name
        int semester
        int total_classes
    }

    attendance {
        int id PK
        string roll_no FK
        int subject_id FK
        date date
        int period
        string status
        float confidence
        datetime marked_at
        datetime outgoing_at
        string camera_source
    }

    faculty {
        int id PK
        string name
        string email
        string password_hash
        string subjects
    }

    hod {
        int id PK
        string name
        string email
        string password_hash
        string department
    }

    alerts {
        int id PK
        string roll_no FK
        string type
        string title
        string message
        datetime created_at
        boolean is_read
    }
```

---

## ⚡ Quick Start Guide

### Prerequisites
- **Python**: Version `3.11` or higher
- **Node.js**: Version `18` or `20+` (with `npm` or `pnpm`)
- **Docker & Docker Compose**: Required for local PostgreSQL with `pgvector`
- **Webcam**: Standard USB webcam or built-in laptop camera (or RTSP stream)

---

### 1. Clone & Configure Environment

```bash
git clone https://github.com/pranaykumarsandela/attendify-.git
cd attendify-
```

Create a `.env` file inside the `backend/` directory:
```bash
cp backend/.env.template backend/.env
```

Ensure your `backend/.env` contains valid credentials:
```env
DATABASE_URL=postgresql+asyncpg://fras_user:fras_password@127.0.0.1:5433/fras_db
SECRET_KEY=super-secret-jwt-key-change-this-in-production
YOLO_CONFIDENCE=0.40
```

---

### 2. Database Setup (Docker pgvector)

Start the PostgreSQL database with the `pgvector` extension pre-installed:
```bash
cd backend
docker compose up -d db
cd ..
```
*The database will be exposed on port `5433` to prevent conflicts with any local PostgreSQL instance.*

---

### 3. Backend Setup

```bash
cd backend

# Create and activate a Python virtual environment
python -m venv venv

# On Windows:
venv\Scripts\activate
# On Linux/macOS:
# source venv/bin/activate

# Install dependencies (PyTorch CPU / GPU + Computer Vision libraries)
pip install -r requirements.txt

# Start the ASGI server (tables are auto-created and seeded on startup)
uvicorn main:app --reload --port 8000
```
*On launch, the backend automatically creates tables, seeds the default HOD account, and loads the FAISS index.*

---

### 4. Frontend Setup

In a new terminal window:
```bash
cd frontend

# Install dependencies
npm install

# Start the Vite development server
npm run dev
```

Navigate to **`http://localhost:5173`** in your browser.

---

### 5. Default Credentials

The system initializes with a default Head of Department (HOD) administrative account:

| Role | Email | Password | Setup Step |
| :--- | :--- | :--- | :--- |
| **🏛️ HOD (Admin)** | `shyamala@gmail.com` | `1` | **Pre-seeded default** |
| **👨‍🏫 Faculty** | *Created via HOD Portal* | *Assigned by HOD* | Login as HOD $\rightarrow$ Admin Portal $\rightarrow$ Add Faculty |
| **🎓 Student** | *Created via HOD Portal* | *Assigned by HOD* | Login as HOD $\rightarrow$ Admin Portal $\rightarrow$ Register Student & Face |
| **👨‍👩‍👧 Parent** | *Parent Email of Student* | *Student Password* | Uses student's assigned parent email to monitor ward |

> [!TIP]
> After logging in as HOD for the first time, navigate to the **Admin Portal** (`/register`) to enroll your faculty members and students with their 5 facial training frames!

---

## ⚙️ Environment Variables

### Backend (`backend/.env`)

| Variable | Description | Default / Example |
| :--- | :--- | :--- |
| `DATABASE_URL` | PostgreSQL connection string (`postgresql+asyncpg://`) | `postgresql+asyncpg://fras_user:fras_password@127.0.0.1:5433/fras_db` |
| `SECRET_KEY` | Secret key used for JWT access token encoding | `super-secret-jwt-key-for-fras-demo` |
| `YOLO_CONFIDENCE` | Minimum confidence threshold for YOLOv8 face detection | `0.40` |
| `USE_RTSP` | Enable physical RTSP IP camera feed instead of webcam | `false` |
| `RTSP_URL` | RTSP stream endpoint (if `USE_RTSP=true`) | `rtsp://admin:pass@192.168.1.64:554/stream1` |
| `TWILIO_ACCOUNT_SID` | Twilio Account SID for WhatsApp notifications | `ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (Optional) |
| `TWILIO_AUTH_TOKEN` | Twilio Authentication Token | `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (Optional) |
| `TWILIO_WHATSAPP_NUMBER`| Twilio WhatsApp sender number | `whatsapp:+14155238886` |

### Frontend (`frontend/.env.production`)

| Variable | Description | Example |
| :--- | :--- | :--- |
| `VITE_API_URL` | Backend REST API root URL | `https://api.yourdomain.com` |
| `VITE_WS_URL` | Backend WebSocket streaming URL | `wss://api.yourdomain.com` |

---

## 📡 API Endpoints

### 🔐 Authentication (`/api/auth`)
- `POST /api/auth/login` — Authenticate user (student, parent, teacher, hod) and issue JWT token.
- `POST /api/auth/change-password` — Update user account password with old password verification.
- `POST /api/auth/forgot-password` — Dispatch password reset OTP / reset link.
- `POST /api/auth/reset-password` — Finalize password reset.

### 📷 Camera & WebSocket (`/api/camera`)
- `WS /api/camera/stream` — Full-duplex WebSocket endpoint for video frame streaming and live detection bounding box broadcasting.
- `POST /api/camera/start` — Start hardware camera feed for a specified subject.
- `POST /api/camera/stop` — Release camera feed.

### 👤 Face Biometric Enrollment (`/api/register/face`)
- `POST /api/register/face` — Enroll student face using 5 captured frames, compute FaceNet embedding, and update FAISS index.
- `POST /api/register/face/check-quality` — Assess frame blur, brightness, and scale before enrollment.

### 📋 Attendance Records (`/api/attendance`)
- `POST /api/attendance/mark` — Direct programmatic attendance check-in.
- `GET /api/attendance/today/{subject_id}` — Retrieve real-time attendance roll for an active lecture session.

### 🚨 Alerts & Finalization (`/api/alerts`)
- `POST /api/alerts/finalize-daily-attendance/{subject_id}` — Finalize class session, mark missing students absent, and trigger email alerts.
- `POST /api/alerts/bulk-low-attendance` — Evaluate whole department and email students/parents with $< 75\%$ attendance.
- `POST /api/alerts/notify-parent/{roll_no}` — Trigger immediate shortage warning to a specific student's parents.
- `GET /api/alerts/{roll_no}` — Fetch alert logs for a student.

### 🏛️ Administration & Management (`/api/admin`)
- `POST /api/admin/student` — Create a new student profile.
- `GET /api/admin/student/{query}` — Search student by roll number or email.
- `PUT /api/admin/student/{roll_no}` — Update student demographics or credentials.
- `DELETE /api/admin/student/{roll_no}` — Delete student, purge attendance records, and rebuild FAISS index.
- `POST /api/admin/faculty` — Provision a new faculty account and assign subjects.
- `POST /api/admin/reset-attendance` — Clear attendance logs while preserving enrolled students and faculty.
- `POST /api/admin/reset-data` — Reset database to initial seed state.

---

## 🚢 Production Deployment

Attendify provides a pre-configured production Docker Compose stack (`docker-compose.prod.yml`) featuring Nginx, PostgreSQL with `pgvector`, Redis, and ASGI multi-worker FastAPI:

```bash
# 1. Clone repository to your production server
git clone https://github.com/pranaykumarsandela/attendify-.git
cd attendify-

# 2. Configure production secrets
cp .env.example .env.prod
nano .env.prod

# 3. Build and launch container stack
docker compose -f docker-compose.prod.yml up -d --build

# 4. Monitor operational health
docker compose -f docker-compose.prod.yml ps
docker compose -f docker-compose.prod.yml logs -f backend
```

Detailed bare-metal deployment procedures, SSL installation with Let's Encrypt, and automated PostgreSQL backup cron configurations are documented in [DEPLOYMENT.md](DEPLOYMENT.md).

---

## 🛠️ Troubleshooting & FAQs

### 1. The browser webcam is not starting
Ensure your browser has granted camera permissions. In Chrome, visit `chrome://settings/content/camera` and ensure `localhost` (or your domain) is allowed.

### 2. FAISS Index Mismatch or Missing Faces
If the database was modified externally or student faces are not matching, rebuild the FAISS index by restarting the backend. On startup, `main.py` queries all embeddings from the `face_embeddings` table and re-indexes them into FAISS in-memory.

### 3. PostgreSQL Connection / IPv6 Resolution Issue (Neon DB)
If connecting to Neon or cloud PostgreSQL fails due to IPv6 routing on local networks, Attendify includes built-in IPv4 address resolution in `database.py`. Ensure your `DATABASE_URL` is properly formatted with the `postgresql+asyncpg://` protocol driver.

### 4. Adjusting Face Recognition Sensitivity
To fine-tune recognition stringency, adjust the cosine similarity threshold in `backend/services/face_engine.py`:
- **Default:** `0.65` (Balanced accuracy & zero false acceptances)
- **High Security:** `0.72` (Requires clearer frontal lighting)
- **Relaxed:** `0.55` (Permits looser matches in low-light environments)

---

## 📄 License & Acknowledgements

This project was developed as a Computer Science & Engineering Mini Project capstone.

- **Computer Vision & Detection**: [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- **Face Embeddings**: [facenet-pytorch](https://github.com/timesler/facenet-pytorch)
- **Vector Similarity Search**: [Facebook AI Similarity Search (FAISS)](https://github.com/facebookresearch/faiss)
- **Relational Vector DB**: [pgvector](https://github.com/pgvector/pgvector)
- **Icons**: [Lucide React](https://lucide.dev/)

---

<div align="center">
  <sub>Built with ❤️ for modern, frictionless educational administration.</sub>
</div>
