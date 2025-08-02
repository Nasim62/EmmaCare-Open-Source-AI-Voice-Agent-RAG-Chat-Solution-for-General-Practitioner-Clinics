# EmmaCare: Open-Source AI Voice Agent & RAG Chat Solution for General Practitioner Clinics

**Objective**
EmmaCare aims to modernize primary care reception by delivering an intelligent, fully open-source voice agent and chat assistant. It combines retrieval-augmented generation (RAG) with offline-capable speech recognition and synthesis to streamline patient interactions, reduce staff workload, and extend accessibility beyond traditional office hours.

**Problem Statement**
GP practices face increasing demand, leading to long phone queues, delayed responses, and administrative strain. Patients often encounter wait times for simple queries—appointment scheduling, prescription refills, or basic medical information—which could be handled automatically. This creates inefficiencies, staff burnout, and can compromise patient satisfaction.

**Use Cases**
- **Appointment Booking & Management**: Instantly schedule, reschedule, or cancel appointments via voice or text.
- **Prescription Refills**: Automate common prescription renewal requests, freeing up staff time.
- **General Inquiries & FAQs**: Answer practice-specific FAQs (opening hours, location, referral processes).
- **Triage & Signposting**: Provide initial triage advice and direct patients to appropriate care pathways.
- **After-Hours Support**: 24/7 basic assistance when the practice is closed, ensuring continuous patient engagement.
- **Accessibility & Inclusivity**: Supports different languages and voice interactions for patients with accessibility needs.

---

## 🔍 Features

- **Retrieval-Augmented Generation** with FAISS & Sentence-Transformers for context-aware responses
- **Local LLM**: GPT-2 via Hugging Face `transformers`—no paid API keys required
- **Offline Voice Agent**:
  - Speech-to-Text with **Vosk**
  - Text-to-Speech with **pyttsx3**
- **Robust Backend**: NestJS API with TypeORM (MySQL) powering `/api/conversation`
- **Modular Frontend**: Next.js chat UI with Axios, easily customizable
- **Zero External Costs**: Completely free, open-source, and runs entirely on local infrastructure

---

## 🚀 Quickstart

### 1. Clone the repository
```bash
git clone https://github.com/<YOUR-USERNAME>/emmacare.git
cd emmacare
```

### 2. Agent (Python RAG + Voice)
```bash
cd agent
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
# source venv/bin/activate

pip install -r requirements.txt

# Add your docs under ./docs/*.md
python ingest.py

uvicorn app:app --reload --port 8000
```

### 3. Backend (NestJS)
```bash
cd ../backend
npm install
cp .env.example .env
# Update .env with your database settings

npm run start:dev
```

### 4. Frontend (Next.js)
```bash
cd ../frontend
npm install
cp .env.local.example .env.local
# Update `.env.local` if needed

npm run dev -p 3001
```

Open [http://localhost:3001](http://localhost:3001) in your browser to start chatting with EMMA.

---

## 📦 Docker Compose (Optional)
```bash
docker-compose up --build
```
Includes services: `db` (MySQL), `backend`, `agent`, `frontend`.

---

## 📑 Environment Variables

**Agent (`agent/.env`):**
```dotenv
FAISS_INDEX_PATH=./faiss_index_dir
VOSK_MODEL_PATH=./models/vosk-model-small-en-us-0.15
```

**Backend (`backend/.env`):**
```dotenv
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASS=yourpass
DB_NAME=voicechat
```

**Frontend (`frontend/.env.local`):**
```dotenv
NEXT_PUBLIC_API_URL=http://localhost:3000/api
```
