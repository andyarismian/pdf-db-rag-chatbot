<template>
  <div class="database-view">
    <div class="card shadow-sm">
      <div class="card-header bg-white d-flex justify-content-between align-items-center">
        <h5 class="mb-0">Text Database</h5>
        <button @click="showAddModal = true" class="btn btn-primary">
          <i class="bi bi-plus-circle"></i> Add Text Entry
        </button>
      </div>

      <div class="card-body">
        <div v-if="error" class="alert alert-danger alert-dismissible fade show">
          {{ error }}
          <button type="button" class="btn-close" @click="error = null"></button>
        </div>

        <div v-if="success" class="alert alert-success alert-dismissible fade show">
          {{ success }}
          <button type="button" class="btn-close" @click="success = null"></button>
        </div>

        <div v-if="loading" class="text-center py-5">
          <div class="spinner-border text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
        </div>

        <div v-else-if="textEntries.length === 0" class="text-center py-5 text-muted">
          <i class="bi bi-database" style="font-size: 3rem;"></i>
          <p class="mt-3">No text entries yet</p>
        </div>

        <div v-else class="table-responsive">
          <table class="table table-hover">
            <thead>
              <tr>
                <th style="width: 50%;">Content</th>
                <th>Date</th>
                <th>Status</th>
                <th class="text-center">Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="entry in textEntries" :key="entry.id">
                <td>
                  <div class="text-truncate" style="max-width: 500px;">
                    {{ entry.content }}
                  </div>
                </td>
                <td>{{ formatDate(entry.created_at) }}</td>
                <td>
                  <span :class="getStatusBadge(entry.status)">
                    {{ entry.status || 'Indexed' }}
                  </span>
                </td>
                <td class="text-center">
                  <div class="btn-group btn-group-sm">
                    <button
                      @click="editEntry(entry)"
                      class="btn btn-outline-primary"
                      title="Edit"
                    >
                      <i class="bi bi-pencil"></i>
                    </button>
                    <button
                      @click="deleteEntry(entry.id)"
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

    <!-- Add/Edit Modal -->
    <div v-if="showAddModal || editingEntry" class="modal fade show d-block" tabindex="-1" style="background: rgba(0,0,0,0.5);">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">{{ editingEntry ? 'Edit' : 'Add' }} Text Entry</h5>
            <button type="button" class="btn-close" @click="closeModal"></button>
          </div>
          <div class="modal-body">
            <form @submit.prevent="saveEntry">
              <div class="mb-3">
                <label for="textContent" class="form-label">Text Content</label>
                <textarea
                  id="textContent"
                  v-model="formData.content"
                  class="form-control"
                  rows="10"
                  placeholder="Enter your text content here..."
                  required
                ></textarea>
                <div class="form-text">
                  This text will be indexed and combined with PDF documents for RAG queries.
                </div>
              </div>
            </form>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" @click="closeModal">Cancel</button>
            <button type="button" class="btn btn-primary" @click="saveEntry" :disabled="saving">
              <span v-if="saving" class="spinner-border spinner-border-sm me-1"></span>
              {{ editingEntry ? 'Update' : 'Save' }}
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import axios from 'axios'

export default {
  name: 'DatabaseView',
  setup() {
    const textEntries = ref([])
    const loading = ref(false)
    const saving = ref(false)
    const error = ref(null)
    const success = ref(null)
    const showAddModal = ref(false)
    const editingEntry = ref(null)
    const formData = ref({
      content: ''
    })

    const fetchEntries = async () => {
      loading.value = true
      try {
        const response = await axios.get('/api/text-entries')
        textEntries.value = response.data.entries || []
      } catch (err) {
        error.value = err?.response?.data?.detail || err.message
      } finally {
        loading.value = false
      }
    }

    onMounted(() => {
      fetchEntries()
    })

    const editEntry = (entry) => {
      editingEntry.value = entry
      formData.value.content = entry.content
    }

    const closeModal = () => {
      showAddModal.value = false
      editingEntry.value = null
      formData.value.content = ''
    }

    const saveEntry = async () => {
      if (!formData.value.content.trim()) return

      saving.value = true
      error.value = null

      try {
        if (editingEntry.value) {
          await axios.put(`/api/text-entries/${editingEntry.value.id}`, formData.value)
          success.value = 'Text entry updated successfully'
        } else {
          await axios.post('/api/text-entries', formData.value)
          success.value = 'Text entry added successfully'
        }
        closeModal()
        await fetchEntries()
      } catch (err) {
        error.value = err?.response?.data?.detail || err.message
      } finally {
        saving.value = false
      }
    }

    const deleteEntry = async (entryId) => {
      if (!confirm('Are you sure you want to delete this entry?')) return

      try {
        await axios.delete(`/api/text-entries/${entryId}`)
        success.value = 'Text entry deleted successfully'
        await fetchEntries()
      } catch (err) {
        error.value = err?.response?.data?.detail || err.message
      }
    }

    const formatDate = (dateString) => {
      if (!dateString) return 'N/A'
      return new Date(dateString).toLocaleString()
    }

    const getStatusBadge = (status) => {
      const statusMap = {
        'indexed': 'badge bg-success',
        'processing': 'badge bg-warning',
        'failed': 'badge bg-danger',
        'pending': 'badge bg-secondary'
      }
      return statusMap[status?.toLowerCase()] || 'badge bg-success'
    }

    return {
      textEntries,
      loading,
      saving,
      error,
      success,
      showAddModal,
      editingEntry,
      formData,
      editEntry,
      closeModal,
      saveEntry,
      deleteEntry,
      formatDate,
      getStatusBadge
    }
  }
}
</script>

<style scoped>
.database-view {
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

.text-truncate {
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
</style>
