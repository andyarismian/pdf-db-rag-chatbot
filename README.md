# PDF Chat RAG - Aplikasi Chat dengan PDF menggunakan RAG

Aplikasi full-stack yang memungkinkan pengguna mengunggah multiple PDF files dan berinteraksi menggunakan interface seperti ChatGPT, powered by PyTorch dan LangChain dengan support Bahasa Indonesia. 

**Status**: ✅ Project scaffolding selesai - Siap untuk development

## Features

✨ **Core Features**
- Upload multiple PDF files
- Extract and process text from PDFs
- Chat interface similar to ChatGPT
- RAG (Retrieval-Augmented Generation) powered responses
- Indonesian language model support
- Real-time chat conversations
- PDF management (view, delete)

🚀 **Technical Highlights**
- FastAPI backend with high performance
- Vue.js 3 modern frontend
- PostgreSQL for persistent storage
- Redis for caching and vector embeddings
- Docker & Docker Compose for easy deployment
- CPU-optimized (Max 16GB RAM)
- PyTorch for model inference
- LangChain for LLM orchestration

## Project Structure

```
pdf-chat-rag/
├── backend/                    # Python FastAPI Backend
│   ├── app/
│   │   ├── main.py            # FastAPI application entry point
│   │   ├── config.py          # Configuration settings
│   │   ├── models/            # SQLAlchemy ORM models
│   │   ├── routes/            # API route handlers
│   │   ├── services/          # Business logic services
│   │   └── utils/             # Utility functions
│   ├── requirements.txt        # Python dependencies
│   ├── Dockerfile             # Docker configuration
│   ├── docker-compose.yml     # Docker Compose for backend services
│   └── .env.example           # Environment variables template
│
├── frontend/                   # Vue.js Frontend
│   ├── src/
│   │   ├── main.js            # Vue app entry point
│   │   ├── App.vue            # Root component
│   │   ├── views/             # Page components
│   │   ├── stores/            # Pinia store (state management)
│   │   ├── components/        # Reusable components
│   │   └── style.css          # Global styles
│   ├── index.html             # HTML entry point
│   ├── package.json           # Node.js dependencies
│   ├── vite.config.js         # Vite configuration
│   ├── Dockerfile             # Docker configuration
│   ├── docker-compose.yml     # Docker Compose
│   └── .env.example           # Environment variables template
│
├── README.md                  # This file
├── Plan.md                    # Development plan and architecture
└── .gitignore                 # Git ignore file
```

## Technology Stack

### Backend
- **Framework**: FastAPI 0.104+
- **Database**: PostgreSQL 15
- **Cache**: Redis 7
- **ML/NLP**:
  - PyTorch 2.1
  - LangChain 0.1
  - Sentence Transformers
  - PyMuPDF (PDF processing)
- **ORM**: SQLAlchemy 2.0
- **API**: Pydantic for validation

### Frontend
- **Framework**: Vue.js 3
- **Build Tool**: Vite 5
- **State Management**: Pinia
- **HTTP Client**: Axios
- **UI Framework**: Vuexy (Bootstrap 5)
- **Router**: Vue Router 4

## Prerequisites

- Docker & Docker Compose (recommended)
- Python 3.9+ (for local development)
- Node.js 16+ (for local development)
- 16GB RAM minimum

## 🚀 Quick Start

### 1. Setup awal (2 menit)
```bash
cd e:\Belajar\vue_python_pdf_chat_rag

# Setup environment files dan folders
python setup.py

# atau manual:
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
```

### 2. Start Backend Services (Terminal 1)
```bash
cd backend
docker-compose up -d

# Verifikasi:
# - Frontend: http://localhost:3000
# - Backend API: http://localhost:8000
# - API Docs: http://localhost:8000/docs
```

### 3. Start Frontend (Terminal 2)
```bash
cd 💻 Local Development Setup

### Backend (Python)
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```
**Access**: http://localhost:8000

### Frontend (Node.js)
```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```
**Access**:
```

2. **Setup environment**
```bash
cp .env.example .env
```

3. **Run development server**
```bash
npm run dev
```

The frontend will be available at http://localhost:5173

## API Endpoints

### Document Management
- `POST /api/documents/upload` - Upload PDF file(s)
- `GET /api/documents` - List all uploaded documents
- `DELETE /api/documents/{id}` - Delete a document

### Chat
- `POST /api/chat` - Send a chat message
- `GET /api/chat/history/{document_id}` - Get chat history

### System
- `GET /health` - Health check
- `GET /` - Root endpoint

API documentation available at: http://localhost:8000/docs

## ⚙️ Configuration

### Backend `.env`
```env
DATABASE_URL=postgresql://postgres:postgres@postgres:5432/pdf_chat_rag
REDIS_URL=redis://redis:6379/0
MODEL_NAME=indic-sentence-transformers/distiluse-base-multilingual-cased-v1
MAX_MEMORY_MB=16000
USE_GPU=False
CORS_ORIGINS=["http://localhost:3000"]
```

### Frontend `.env`` | Get chat history |
| GET | `/health` | Health check |
| GET | `/` | Root endpoint |

**API Documentation**: http://localhost:8000/docs (Swagger UI)

### Running Tests
```bash
# Backend tests
cd backend
pytest
🛠️ Commands Cheatsheet

### Docker
```bash
# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Check status
docker-compose ps
```

### Database
```bash
# Connect to PostgreSQL
docker exec -it pdf_chat_postgres psql -U postgres -d pdf_chat_rag

# Backup database
docker exec pdf_chat_postgres pg_dump -U postgres pdf_chat_rag > backup.sql

# Reset database
docker exec pdf_chat_postgres psql -U postgres -d pdf_chat_rag \
  -c "DROP SCHEMA public CASCADE; CREATE SCHEMA public;"
```

### Code Quality
```bash
# Backend
cd backend
flake8 app
bla🏗️ Architecture

### Request Flow
1. User upload PDF via Vue.js frontend
2. FastAPI backend receive dan extract text (PyMuPDF)
3. Text di-split menjadi chunks
4. Chunks di-embed menggunakan Sentence Transformers
5. Embeddings disimpan di Redis untuk fast retrieval
6. User kirim query via chat interface
7. Query di-embed dan similar chunks di-retrieve (RAG)
8. LLM generate response berdasarkan context
9. Response dikirim ke frontend dan ditampilkan

### Database Models
- **Users**: User accounts
- **Documents**: Uploaded PDF metadata & content
- **DocumentEmbeddings**: Vector embeddings untuk RAG
- **ChatMessages**: Chat history

## 📊 Project Structure

```
├── backend/
│   ├── app/
│   │   ├── main.py           (FastAPI entry point)
│   │   ├── config.py         (Configuration)
│   │   ├── models/           (Database models)
│   │   ├── routes/           (API endpoints)
│   │   ├── services/         (Business logic)
│   │   └── utils/            (Utilities)
│   ├── storage/uploads/      (PDF storage)
│   ├── Dockerfile
│   └── docker-compose.yml
│
├── frontend/
│   ├── src/
│   │   ├── views/            (Pages)
│   │   ├── components/       (Reusable components)
│   │   ├── stores/           (Pinia state)
│   │   └── style.css         (Styling)
│   ├── Dockerfile
│   └── docker-compose.yml
│
├── README.md                 (This file)
├── Plan.md                   (Development roadmap)
└── setup.py                  (Initial setup)
```

## 🔧 Troubleshooting

| Issue | Solution |
|-------|----------|
| Database connection error | Check `docker logs pdf_chat_postgres` |
| Redis connection error | Check `docker logs pdf_chat_redis` |
| Port already in use | Change port di docker-compose.yml |
| Out of memory | Reduce model size atau increase available memory |

## 📖 Documentation

- **Plan.md** - Development roadmap dan detailed implementation guide
- **README.md** - This file (overview & quick start)

## 🎯 Next Steps

1. Baca [Plan.md](Plan.md) untuk development roadmap
2. Run `python setup.py` untuk initial setup
3. Start services dengan Docker Compose
4. Test API di http://localhost:8000/docs
5. Mulai implementation sesuai Plan.md

## 📋 Fitur Roadmap

- [ ] User authentication
- [ ] Indonesian LLM integration
- [ ] Advanced RAG dengan semantic chunking
- [ ] Real-time collaboration
- [ ] Document sharing
- [ ] Analytics dashboard
- [ ] Export chat history
- [ ] Multiple user sessions

## 📄 License

MIT - Feel free to use untuk personal dan commercial projects
## Acknowledgments

- PyTorch & Hugging Face for ML models
- FastAPI for the amazing framework
- Vue.js team for the frontend framework
- LangChain for LLM orchestration
