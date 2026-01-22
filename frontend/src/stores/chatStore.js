import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

// Configure axios defaults
axios.defaults.baseURL = API_BASE_URL
axios.defaults.headers.common['Content-Type'] = 'application/json'

export const useChatStore = defineStore('chat', () => {
  const messages = ref([])
  const selectedPdf = ref(null)
  const uploadedPdfs = ref([])
  const isLoading = ref(false)

  const fetchDocuments = async () => {
    const { data } = await axios.get('/api/documents')
    uploadedPdfs.value = data.documents || []
    return uploadedPdfs.value
  }

  const uploadPdf = async (file) => {
    const formData = new FormData()
    formData.append('files', file) // backend expects 'files' parameter

    try {
      const response = await axios.post('/api/documents/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      })
      const uploaded = response.data?.files?.[0]
      if (uploaded) {
        uploadedPdfs.value = [...uploadedPdfs.value, uploaded]
      }
      return uploaded
    } catch (error) {
      console.error('Error uploading PDF:', error)
      throw error
    }
  }

  const sendMessage = async (query) => {
    isLoading.value = true
    try {
      // Query all documents (pass 0 or omit document_id to search all)
      const response = await axios.post('/api/chat', {
        document_id: 0,  // 0 means search all documents
        query: query,
      })
      return response.data
    } catch (error) {
      console.error('Error sending message:', error)
      throw error
    } finally {
      isLoading.value = false
    }
  }

  const deletePdf = async (documentId) => {
    try {
      await axios.delete(`/api/documents/${documentId}`)
      uploadedPdfs.value = uploadedPdfs.value.filter((pdf) => pdf.id !== documentId)
      if (selectedPdf.value?.id === documentId) {
        selectedPdf.value = null
        messages.value = []
      }
    } catch (error) {
      console.error('Error deleting PDF:', error)
      throw error
    }
  }

  return {
    messages,
    selectedPdf,
    uploadedPdfs,
    isLoading,
    fetchDocuments,
    uploadPdf,
    sendMessage,
    deletePdf,
  }
})
