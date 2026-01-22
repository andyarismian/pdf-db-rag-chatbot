# Development Plan & Architecture

Aplikasi PDF Chat RAG untuk mengunggah dan berinteraksi dengan multiple PDF files menggunakan Retrieval-Augmented Generation dengan support Bahasa Indonesia.

## Arsitektur Aplikasi

```
pdf_chat_rag/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── utils/
│   │   └── requirements.txt
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── views/
│   │   ├── App.vue
│   │   └── main.js
│   ├── public/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── package.json
│   └── .env.example
│
├── README.md
├── Plan.md
└── .gitignore
```

## Backend Development Plan

### 1. Setup FastAPI
- [ ] Initialize FastAPI project structure
- [ ] Create main.py dengan FastAPI app instance
- [ ] Setup CORS middleware
- [ ] Configure logging

### 2. PDF Upload & Processing
- [ ] Implement PDF upload endpoint (accept multiple files)
- [ ] Use PyMuPDF/PyPDF2 untuk extract text
- [ ] Create pdf_service.py untuk handle PDF reading
- [ ] Store PDF files di storage/pdfs dengan metadata di database

### 3. Database Setup (PostgreSQL)
- [ ] Setup SQLAlchemy ORM
- [ ] Create models untuk:
  - Users
  - PDF Documents
  - Chat History
  - Vector Embeddings
- [ ] Migration scripts

### 4. RAG (Retrieval-Augmented Generation) Implementation
- [ ] Setup embedding model untuk Indonesian (misalnya: sentence-transformers)
- [ ] Create vector store dengan Redis/PostgreSQL untuk semantic search
- [ ] Implement retriever logic untuk fetch relevant context dari uploaded PDFs

### 5. LLM Integration
- [ ] Load Indonesian language model dengan PyTorch
- [ ] Integrate dengan LangChain
- [ ] Setup prompt templates untuk RAG
- [ ] Implement chat endpoint yang:
  - Menerima user query
  - Retrieve relevant context dari uploaded PDFs
  - Generate response menggunakan LLM
  - Return answer ke frontend

### 6. Optimization untuk CPU
- [ ] Model quantization (int8/fp16) untuk reduce memory usage
- [ ] Batch processing untuk requests
- [ ] Memory management strategies
- [ ] Set max_memory: 16GB dalam config

### 7. Docker Setup
- [ ] Create Dockerfile untuk Python backend
- [ ] Create docker-compose.yml dengan:
  - FastAPI service
  - PostgreSQL service
  - Redis service
- [ ] Volume management untuk uploaded PDFs

## Frontend Development Plan

### 1. Setup Vue.js
- [ ] Initialize Vue 3 project
- [ ] Setup Vue Router untuk navigation
- [ ] Setup Pinia untuk state management

### 2. Chat Interface
- [ ] Create ChatView component (mirip ChatGPT)
- [ ] Message display component
- [ ] User input component
- [ ] Real-time message updates

### 3. PDF Upload Feature
- [ ] Create PDFUpload component
- [ ] Support multiple file uploads
- [ ] Show upload progress
- [ ] Display uploaded PDF list
- [ ] Delete PDF functionality

### 4. API Integration
- [ ] Setup Axios instance dengan error handling
- [ ] Create API service untuk:
  - Upload PDF
  - Send chat message
  - Get chat history
  - Delete PDF
- [ ] Implement loading states dan error handling

### 5. UI/UX
- [ ] Responsive design
- [ ] Dark mode support
- [ ] Styling dengan Vuexy UI (Bootstrap 5)
- [ ] Mobile optimization

### 6. Docker Setup
- [ ] Create Dockerfile untuk Vue frontend
- [ ] Create docker-compose.yml
- [ ] Environment configuration

## Tech Stack

### Backend
- **Framework**: FastAPI
- **Database**: PostgreSQL (documents, chat history)
- **Cache/Vector Store**: Redis
- **ML/NLP**:
  - PyTorch (model inference)
  - LangChain (orchestration)
  - sentence-transformers (embeddings)
  - PyMuPDF/PyPDF2 (PDF reading)
  - Indic-NLP atau similar (Indonesian support)
- **ORM**: SQLAlchemy
- **API Documentation**: FastAPI auto docs
- **Containerization**: Docker & Docker Compose

### Frontend
- **Framework**: Vue.js 3
- **Routing**: Vue Router
- **State Management**: Pinia
- **HTTP Client**: Axios
- **UI Framework**: Vuexy (Bootstrap 5)
- **Containerization**: Docker & Docker Compose

## Implementation Roadmap

### ✅ Phase 1: Project Setup (DONE)
- [x] Project structure created
- [x] Backend scaffolding (FastAPI)
- [x] Frontend scaffolding (Vue.js)
- [x] Database models defined
- [x] Services implemented (PDF, RAG)
- [x] API routes created
- [x] Docker setup complete
- [x] Documentation provided

### 🔄 Phase 2: Backend Implementation (IN PROGRESS)

#### 2.1 LLM Integration
- [ ] Load Indonesian language model
- [ ] Implement response generation
- [ ] Setup prompt templates
- [ ] Test dengan sample queries

#### 2.2 Database & Persistence
- [ ] Create Alembic migrations
- [ ] Test database operations
- [ ] Setup backup strategy
- [ ] Document schema

#### 2.3 Authentication & Security
- [ ] Implement JWT authentication
- [ ] Add API key management
- [ ] Setup rate limiting
- [ ] Input validation & sanitization

#### 2.4 Testing & Quality
- [ ] Unit tests untuk services
- [ ] Integration tests untuk API
- [ ] Error handling improvements
- [ ] Code quality check (flake8, black)

### 📋 Phase 3: Frontend Implementation (PENDING)

#### 3.1 API Integration
- [ ] Connect upload endpoint
- [ ] Connect chat endpoint
- [ ] Handle errors properly
- [ ] Show loading states

#### 3.2 User Experience
- [ ] Upload progress indicator
- [ ] Chat message animations
- [ ] Error notifications
- [ ] Success messages

#### 3.3 Features
- [ ] Chat history persistence
- [ ] PDF metadata display
- [ ] Search functionality
- [ ] Export chat history

#### 3.4 Testing
- [ ] Component tests
- [ ] E2E tests
- [ ] Cross-browser testing
- [ ] Mobile responsiveness

### 🚀 Phase 4: DevOps & Deployment (PENDING)

#### 4.1 CI/CD Pipeline
- [ ] GitHub Actions setup
- [ ] Automated testing
- [ ] Docker image building
- [ ] Deployment automation

#### 4.2 Production Environment
- [ ] Environment configuration
- [ ] Database backup strategy
- [ ] Monitoring & logging
- [ ] Performance tuning

#### 4.3 Deployment
- [ ] Cloud platform setup (AWS/Azure/GCP)
- [ ] Domain & SSL setup
- [ ] CDN configuration
- [ ] Scaling configuration

## Database Models

### Users Table
```sql
id (PK)
username (UNIQUE)
email (UNIQUE)
hashed_password
created_at, updated_at
```

### Documents Table
```sql
id (PK)
user_id (FK)
filename, original_filename
file_path, file_size
content (extracted text)
num_pages
created_at, updated_at
```

### DocumentEmbeddings Table
```sql
id (PK)
document_id (FK)
chunk_index
chunk_text
embedding (binary vector)
similarity_score
created_at
```

### ChatMessages Table
```sql
id (PK)
user_id (FK)
user_message
bot_response
relevant_document_ids
created_at, updated_at
```

## API Design

### Documents API
```
POST   /api/documents/upload    - Upload PDF(s)
GET    /api/documents           - List documents
GET    /api/documents/{id}      - Get document detail
DELETE /api/documents/{id}      - Delete document
```

### Chat API
```
POST   /api/chat                - Send message dengan RAG
GET    /api/chat/history/{id}   - Get chat history
```

### System API
```
GET    /health                  - Health check
GET    /                        - Info endpoint
```

## Performance Optimization

### Memory Management
- Model quantization (int8/fp16)
- Batch processing requests
- Efficient embedding storage
- Redis caching strategy

### Database Optimization
- Proper indexing
- Connection pooling
- Query optimization
- Regular maintenance

### Deployment
- Docker image optimization
- Horizontal scaling readiness
- Load balancing setup
- Cache strategy

## Security Considerations

### Authentication
- JWT tokens untuk API
- Secure password hashing (bcrypt)
- CORS configuration
- Rate limiting

### Data Protection
- Encrypt sensitive data
- Secure file uploads
- Input validation
- Error handling (no sensitive info)

### Infrastructure
- Use environment variables
- Network security groups
- HTTPS/TLS certificates
- Regular security updates

## Monitoring & Logging

### Application Logging
- Request/response logging
- Error tracking
- Performance metrics
- User activity logs

### Infrastructure Monitoring
- CPU/Memory usage
- Database performance
- Cache hit rates
- API response times

### Alerts & Notifications
- Error rate alerts
- Performance degradation
- Disk space warnings
- Service health checks

## Deployment Checklist

Before deploying to production:

- [ ] All tests passing
- [ ] Code review completed
- [ ] Security audit done
- [ ] Performance testing done
- [ ] Database backups configured
- [ ] Monitoring setup
- [ ] Documentation updated
- [ ] Environment variables configured
- [ ] SSL certificates installed
- [ ] Load testing completed

## Resources & References

### Documentation
- [FastAPI Docs](https://fastapi.tiangolo.com)
- [Vue.js 3 Docs](https://vuejs.org)
- [SQLAlchemy Docs](https://www.sqlalchemy.org)
- [LangChain Docs](https://python.langchain.com)

### Tools
- [Swagger UI](http://localhost:8000/docs)
- [PostgreSQL Client](https://www.postgresql.org/download)
- [Redis CLI](https://redis.io/docs/manual/cli)

## Support & Contact

Untuk issues atau pertanyaan:
1. Check dokumentasi terlebih dahulu
2. Review code comments
3. Check API docs di /docs
4. Consult Plan.md atau README.md
