<template>
  <div class="documents-view">
    <div class="card shadow-sm">
      <div class="card-header bg-white d-flex justify-content-between align-items-center">
        <h5 class="mb-0">Document List</h5>
        <button @click="triggerFileInput" class="btn btn-primary">
          <i class="bi bi-upload"></i> Upload PDF
        </button>
        <input
          ref="fileInput"
          type="file"
          multiple
          accept=".pdf"
          @change="handleFileUpload"
          class="d-none"
        />
      </div>

      <div class="card-body">
        <div v-if="uploadError" class="alert alert-danger alert-dismissible fade show">
          {{ uploadError }}
          <button type="button" class="btn-close" @click="uploadError = null"></button>
        </div>

        <div v-if="loading" class="text-center py-5">
          <div class="spinner-border text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
        </div>

        <div v-else-if="documents.length === 0" class="text-center py-5 text-muted">
          <i class="bi bi-file-earmark-pdf" style="font-size: 3rem;"></i>
          <p class="mt-3">No documents uploaded yet</p>
        </div>

        <div v-else class="table-responsive">
          <table class="table table-hover">
            <thead>
              <tr>
                <th>Filename</th>
                <th>Pages</th>
                <th>Size</th>
                <th class="text-center">Redis Status</th>
                <th class="text-center">Vector Status</th>
                <th>Uploaded</th>
                <th class="text-center">Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="doc in documents" :key="doc.id">
                <td>
                  <div class="d-flex align-items-center">
                    <i class="bi bi-file-earmark-pdf text-danger me-2"></i>
                    <span class="fw-medium">{{ doc.filename }}</span>
                  </div>
                </td>
                <td>{{ doc.pages }} pages</td>
                <td>{{ formatFileSize(doc.size) }}</td>
                <td class="text-center">
                  <span :class="getStatusBadge(doc.redis_status)">
                    {{ doc.redis_status || 'Checking...' }}
                  </span>
                </td>
                <td class="text-center">
                  <span :class="getStatusBadge(doc.vector_status)">
                    {{ doc.vector_status || 'Checking...' }}
                  </span>
                </td>
                <td>{{ formatDate(doc.created_at) }}</td>
                <td class="text-center">
                  <div class="btn-group btn-group-sm">
                    <button
                      @click="viewDocument(doc)"
                      class="btn btn-outline-primary"
                      title="View Details"
                    >
                      <i class="bi bi-eye"></i>
                    </button>
                    <button
                      @click="deleteDocument(doc.id)"
                      class="btn btn-outline-danger"
                      title="Delete"
                    >
                      <i class="bi bi-trash"></i>
                    </button>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- Document Detail Modal -->
    <div v-if="selectedDocument" class="modal fade show d-block" tabindex="-1" style="background: rgba(0,0,0,0.5);">
      <div class="modal-dialog modal-lg modal-dialog-scrollable">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Document Details</h5>
            <button type="button" class="btn-close" @click="selectedDocument = null"></button>
          </div>
          <div class="modal-body">
            <dl class="row">
              <dt class="col-sm-3">Filename</dt>
              <dd class="col-sm-9">{{ selectedDocument.filename }}</dd>

              <dt class="col-sm-3">Pages</dt>
              <dd class="col-sm-9">{{ selectedDocument.pages }}</dd>

              <dt class="col-sm-3">Size</dt>
              <dd class="col-sm-9">{{ formatFileSize(selectedDocument.size) }}</dd>

              <dt class="col-sm-3">Redis Status</dt>
              <dd class="col-sm-9">
                <span :class="getStatusBadge(selectedDocument.redis_status)">
                  {{ selectedDocument.redis_status || 'Unknown' }}
                </span>
              </dd>

              <dt class="col-sm-3">Vector Status</dt>
              <dd class="col-sm-9">
                <span :class="getStatusBadge(selectedDocument.vector_status)">
                  {{ selectedDocument.vector_status || 'Unknown' }}
                </span>
              </dd>

              <dt class="col-sm-3">Uploaded At</dt>
              <dd class="col-sm-9">{{ formatDate(selectedDocument.created_at) }}</dd>
            </dl>

            <div class="mt-4">
              <h6>Content Preview</h6>
              <div class="p-3 bg-light rounded" style="max-height: 300px; overflow-y: auto;">
                <pre class="mb-0 small">{{ selectedDocument.content?.substring(0, 1000) }}...</pre>
              </div>
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" @click="selectedDocument = null">Close</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useChatStore } from '@/stores/chatStore'
import { storeToRefs } from 'pinia'

export default {
  name: 'DocumentListView',
  setup() {
    const chatStore = useChatStore()
    const { uploadedPdfs: documents } = storeToRefs(chatStore)
    const { fetchDocuments, uploadPdf, deletePdf } = chatStore

    const fileInput = ref(null)
    const loading = ref(false)
    const uploadError = ref(null)
    const selectedDocument = ref(null)

    onMounted(async () => {
      loading.value = true
      try {
        await fetchDocuments()
      } catch (error) {
        uploadError.value = error?.response?.data?.detail || error.message
      } finally {
        loading.value = false
      }
    })

    const triggerFileInput = () => {
      fileInput.value?.click()
    }

    const handleFileUpload = async (event) => {
      const files = event.target.files
      if (!files?.length) return

      uploadError.value = null
      loading.value = true

      for (const file of files) {
        try {
          await uploadPdf(file)
        } catch (error) {
          uploadError.value = error?.response?.data?.detail || error.message
        }
      }

      loading.value = false
      if (fileInput.value) {
        fileInput.value.value = ''
      }
    }

    const viewDocument = async (doc) => {
      selectedDocument.value = doc
    }

    const deleteDocument = async (docId) => {
      if (!confirm('Are you sure you want to delete this document?')) return

      try {
        await deletePdf(docId)
      } catch (error) {
        uploadError.value = error?.response?.data?.detail || error.message
      }
    }

    const formatFileSize = (bytes) => {
      if (!bytes) return '0 B'
      const k = 1024
      const sizes = ['B', 'KB', 'MB', 'GB']
      const i = Math.floor(Math.log(bytes) / Math.log(k))
      return Math.round((bytes / Math.pow(k, i)) * 100) / 100 + ' ' + sizes[i]
    }

    const formatDate = (dateString) => {
      if (!dateString) return 'N/A'
      return new Date(dateString).toLocaleString()
    }

    const getStatusBadge = (status) => {
      const statusMap = {
        'stored': 'badge bg-success',
        'indexed': 'badge bg-success',
        'processing': 'badge bg-warning',
        'failed': 'badge bg-danger',
        'pending': 'badge bg-secondary'
      }
      return statusMap[status?.toLowerCase()] || 'badge bg-secondary'
    }

    return {
      fileInput,
      loading,
      uploadError,
      documents,
      selectedDocument,
      triggerFileInput,
      handleFileUpload,
      viewDocument,
      deleteDocument,
      formatFileSize,
      formatDate,
      getStatusBadge
    }
  }
}
</script>

<style scoped>
.documents-view {
  max-width: 1400px;
}

.card {
  border: none;
  border-radius: 8px;
}

.card-header {
  border-bottom: 1px solid #e9ecef;
  padding: 1.25rem 1.5rem;
}

.table th {
  font-weight: 600;
  color: #6c757d;
  font-size: 0.875rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.modal.show {
  display: block;
}
</style>
