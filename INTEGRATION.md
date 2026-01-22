# Frontend-Backend Integration Guide

## Overview
Aplikasi PDF Chat RAG dengan Vue.js frontend dan FastAPI backend yang sudah terintegrasi.

## Architecture

```
┌─────────────────┐         ┌─────────────────┐
│                 │         │                 │
│   Vue Frontend  │ ◄─────► │  FastAPI Backend│
│   (Port 5173)   │  HTTP   │   (Port 8000)   │
│                 │         │                 │
└─────────────────┘         └────────┬────────┘
                                     │
                        ┌────────────┼────────────┐
                        │            │            │
                 ┌──────▼──────┐  ┌──▼───────┐  ┌▼─────────┐
                 │             │  │          │  │          │
                 │  PostgreSQL │  │  Redis   │  │  Models  │
                 │  (Port 5432)│  │(Port 6379│  │ (Volume) │
                 │             │  │          │  │          │
                 └─────────────┘  └──────────┘  └──────────┘
```

## Services

### Frontend (Vue.js)
- **Port**: 5173
- **Framework**: Vue 3.3.4 + Vite 5.0.8
- **UI Library**: Bootstrap 5.3.0 + bootstrap-vue-next
- **State Management**: Pinia 2.1.6
- **Routing**: Vue Router 4.2.5
- **API Client**: Axios 1.6.2

### Backend (FastAPI)
- **Port**: 8000
- **Framework**: FastAPI 0.104.1
- **Server**: Uvicorn 0.24.0
- **Database**: PostgreSQL 15 + SQLAlchemy 2.0.23
- **Cache**: Redis 5.0.1
- **ML/NLP**: PyTorch 2.1.1, Transformers 4.36.2, sentence-transformers 5.2.0, LangChain 0.1.1

### Database (PostgreSQL)
- **Port**: 5432
- **Version**: 15-alpine
- **Database**: pdf_chat_rag
- **Persistence**: Volume `postgres_data`

### Cache (Redis)
- **Port**: 6379
- **Version**: 7-alpine
- **Persistence**: Volume `redis_data`

## API Endpoints

### Documents API

#### Upload PDF
```http
POST /api/documents/upload
Content-Type: multipart/form-data

files: PDF file(s)
```

**Response**:
```json
[
  {
    "id": 1,
    "filename": "document.pdf",
    "num_pages": 10,
    "status": "processed"
  }
]
```

#### Get Document
```http
GET /api/documents/{document_id}
```

#### Delete Document
```http
DELETE /api/documents/{document_id}
```

#### List Documents
```http
GET /api/documents
```

### Chat API

#### Send Message
```http
POST /api/chat
Content-Type: application/json

{
  "document_id": 1,
  "query": "Your question about the document"
}
```

**Response**:
```json
{
  "user_message": "Your question",
  "bot_response": "AI generated answer",
  "relevant_docs": ["Relevant context 1", "Relevant context 2"]
}
```

### Health Check
```http
GET /health
GET /
```

## Frontend Configuration

### Environment Variables (.env)
```env
VITE_API_URL=http://localhost:8000
```

### API Integration (chatStore.js)
```javascript
// Base configuration
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'
axios.defaults.baseURL = API_BASE_URL

// Upload PDF
await axios.post('/api/documents/upload', formData, {
  headers: { 'Content-Type': 'multipart/form-data' }
})

// Send chat message
await axios.post('/api/chat', {
  document_id: selectedPdf.value.id,
  query: query
})

// Delete document
await axios.delete(`/api/documents/${documentId}`)
```

## CORS Configuration

Backend sudah configured untuk accept requests dari frontend:

```python
# backend/app/config.py
CORS_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:8080",
    "http://localhost:5173",  # Vue development server
]
```

## Model Caching

Models di-download saat Docker build dan disimpan di persistent volume untuk offline usage:

```yaml
# docker-compose.yml
volumes:
  - backend_models:/app/models

# Environment variables
TRANSFORMERS_CACHE=/app/models
SENTENCE_TRANSFORMERS_HOME=/app/models
```

Models yang di-cache:
- `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (untuk embedding)
- `indobert-base-p1` (untuk Indonesian language support)

## Running the Application

### Start All Services
```bash
docker-compose up -d
```

### Check Service Status
```bash
docker-compose ps
```

Expected output:
```
NAME                STATUS                   PORTS
pdf_chat_backend    Up (healthy)            0.0.0.0:8000->8000/tcp
pdf_chat_frontend   Up (healthy)            0.0.0.0:5173->5173/tcp
pdf_chat_postgres   Up (healthy)            0.0.0.0:5432->5432/tcp
pdf_chat_redis      Up (healthy)            0.0.0.0:6379->6379/tcp
```

### View Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Stop All Services
```bash
docker-compose down
```

### Rebuild Service
```bash
# Rebuild backend
docker-compose up -d --build backend

# Rebuild frontend
docker-compose up -d --build frontend
```

## Accessing the Application

### Frontend
- URL: http://localhost:5173
- Hot reload enabled for development

### Backend
- API: http://localhost:8000
- API Docs (Swagger): http://localhost:8000/docs
- API Docs (ReDoc): http://localhost:8000/redoc

### Database
- Host: localhost
- Port: 5432
- Database: pdf_chat_rag
- User: postgres
- Password: postgres

### Redis
- Host: localhost
- Port: 6379

## Development Workflow

### Frontend Development
Frontend menggunakan Vite dev server dengan hot reload:
1. Edit files di `frontend/src/`
2. Changes akan ter-reload otomatis
3. Browser refresh otomatis

### Backend Development
Backend menggunakan uvicorn dengan auto-reload (jika DEBUG=True):
1. Edit files di `backend/app/`
2. Container akan restart otomatis
3. API changes langsung available

### Database Migrations
```bash
# Generate migration
docker-compose exec backend alembic revision --autogenerate -m "description"

# Run migrations
docker-compose exec backend alembic upgrade head

# Rollback migration
docker-compose exec backend alembic downgrade -1
```

## Troubleshooting

### Backend unhealthy
```bash
# Check logs
docker-compose logs backend

# Common issues:
# - sentence-transformers compatibility → sudah fixed dengan >=2.3.0
# - Model download → check TRANSFORMERS_CACHE volume
# - Database connection → verify postgres is healthy
```

### Frontend unhealthy  
```bash
# Check logs
docker-compose logs frontend

# Common issues:
# - npm install failed → rebuild with --no-cache
# - Port 5173 in use → change port in docker-compose.yml
# - API connection → verify backend is healthy
```

### Database connection issues
```bash
# Check postgres logs
docker-compose logs postgres

# Verify connection
docker-compose exec backend python -c "from app.models.database_session import init_db; init_db()"
```

### CORS errors
Jika ada CORS errors di browser console:
1. Verify VITE_API_URL di frontend/.env
2. Verify CORS_ORIGINS di backend/app/config.py includes frontend URL
3. Restart backend service

## Performance Tips

### Model Loading
- Models di-load secara lazy (on first request)
- First request mungkin lebih lambat (~5-10 detik)
- Subsequent requests lebih cepat karena model sudah di-memory

### Database Performance
- Use connection pooling (already configured)
- Add indexes untuk frequently queried fields
- Monitor slow queries dengan pg_stat_statements

### Redis Caching
- Document embeddings di-cache di Redis
- Cache invalidation on document update/delete
- TTL configured untuk automatic cleanup

## Security Notes

⚠️ **Production Deployment**:
- Change SECRET_KEY di backend/app/config.py
- Use strong database passwords
- Enable HTTPS
- Configure proper CORS origins
- Add authentication/authorization
- Enable rate limiting
- Add input validation
- Scan for vulnerabilities

## Next Steps

1. ✅ Backend build completion (waiting for torch download)
2. ✅ Backend service health verification
3. ⏳ Test PDF upload from frontend
4. ⏳ Test chat functionality
5. ⏳ Verify model caching works
6. ⏳ Add authentication
7. ⏳ Add file upload progress indicator
8. ⏳ Add error handling UI
9. ⏳ Add loading states
10. ⏳ Deploy to production
