<template>
  <div class="chat-view">
    <div class="chat-container-full">
      <!-- Messages Area -->
      <div class="messages-container" ref="messagesContainer">
        <div v-if="messages.length === 0" class="empty-state">
          <div class="empty-content">
            <i class="bi bi-chat-dots" style="font-size: 4rem; color: #667eea;"></i>
            <h3 class="mt-4 mb-2">How can I help you today?</h3>
            <p class="text-muted">Ask me anything about your documents</p>
          </div>
        </div>

        <div v-else class="messages-list">
          <div v-for="message in messages" :key="message.id" class="message-wrapper">
            <div :class="['message', message.role === 'user' ? 'message-user' : 'message-bot']">
              <div class="message-avatar">
                <i :class="message.role === 'user' ? 'bi bi-person-fill' : 'bi bi-robot'"></i>
              </div>
              <div class="message-content">
                <div class="message-text">{{ message.content }}</div>
              </div>
            </div>
          </div>

          <!-- Loading indicator -->
          <div v-if="isLoading" class="message-wrapper">
            <div class="message message-bot">
              <div class="message-avatar">
                <i class="bi bi-robot"></i>
              </div>
              <div class="message-content">
                <div class="typing-indicator">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Input Area -->
      <div class="input-container">
        <div class="input-wrapper">
          <textarea
            v-model="userInput"
            @keydown.enter.exact.prevent="sendMessage"
            @keydown.enter.shift.exact="userInput += '\n'"
            :disabled="isLoading"
            class="chat-input"
            placeholder="Message..."
            rows="1"
            ref="textareaRef"
          ></textarea>
          <button
            @click="sendMessage"
            :disabled="isLoading || !userInput.trim()"
            class="send-button"
          >
            <i class="bi bi-send-fill"></i>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { onMounted, ref, nextTick, watch } from 'vue'
import { storeToRefs } from 'pinia'
import { useChatStore } from '@/stores/chatStore'

export default {
  name: 'ChatView',
  setup() {
    const chatStore = useChatStore()
    const { messages, isLoading } = storeToRefs(chatStore)
    const { sendMessage: sendMessageApi } = chatStore

    const userInput = ref('')
    const textareaRef = ref(null)
    const messagesContainer = ref(null)

    // Auto-resize textarea
    const adjustTextareaHeight = () => {
      if (textareaRef.value) {
        textareaRef.value.style.height = 'auto'
        textareaRef.value.style.height = textareaRef.value.scrollHeight + 'px'
      }
    }

    watch(userInput, () => {
      adjustTextareaHeight()
    })

    // Scroll to bottom when new messages arrive
    watch(messages, () => {
      nextTick(() => {
        if (messagesContainer.value) {
          messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
        }
      })
    }, { deep: true })

    const sendMessage = async () => {
      if (!userInput.value.trim() || isLoading.value) return

      const content = userInput.value.trim()
      messages.value.push({
        id: Date.now(),
        role: 'user',
        content,
      })
      userInput.value = ''
      
      // Reset textarea height
      if (textareaRef.value) {
        textareaRef.value.style.height = 'auto'
      }

      try {
        const response = await sendMessageApi(content)
        const reply = response?.bot_response || 'No response from the model yet.'
        messages.value.push({
          id: Date.now() + 1,
          role: 'bot',
          content: reply,
        })
      } catch (error) {
        const errorMsg = error?.response?.data?.detail || error.message || 'Error contacting backend.'
        messages.value.push({
          id: Date.now() + 2,
          role: 'bot',
          content: `Error: ${errorMsg}`,
        })
      }
    }

    onMounted(() => {
      // Initialize with welcome message if empty
      if (messages.value.length === 0) {
        messages.value = []
      }
    })

    return {
      userInput,
      messages,
      isLoading,
      textareaRef,
      messagesContainer,
      sendMessage,
    }
  },
}
</script>

<style scoped>
.chat-view {
  height: 100%;
  display: flex;
  flex-direction: column;
}

.chat-container-full {
  flex: 1;
  display: flex;
  flex-direction: column;
  max-width: 900px;
  margin: 0 auto;
  width: 100%;
  height: 100%;
}

.messages-container {
  flex: 1;
  overflow-y: auto;
  padding: 2rem 1rem;
  scroll-behavior: smooth;
}

.empty-state {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 100%;
}

.empty-content {
  text-align: center;
  max-width: 500px;
}

.messages-list {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.message-wrapper {
  width: 100%;
}

.message {
  display: flex;
  gap: 1rem;
  padding: 1.5rem 1rem;
}

.message-user {
  background: transparent;
}

.message-bot {
  background: #f8f9fa;
  border-radius: 8px;
}

.message-avatar {
  flex-shrink: 0;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.25rem;
}

.message-user .message-avatar {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.message-bot .message-avatar {
  background: #e9ecef;
  color: #495057;
}

.message-content {
  flex: 1;
  min-width: 0;
}

.message-text {
  line-height: 1.6;
  color: #212529;
  white-space: pre-wrap;
  word-wrap: break-word;
}

.typing-indicator {
  display: flex;
  gap: 4px;
  padding: 8px 0;
}

.typing-indicator span {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #667eea;
  animation: typing 1.4s infinite;
}

.typing-indicator span:nth-child(2) {
  animation-delay: 0.2s;
}

.typing-indicator span:nth-child(3) {
  animation-delay: 0.4s;
}

@keyframes typing {
  0%, 60%, 100% {
    opacity: 0.3;
    transform: translateY(0);
  }
  30% {
    opacity: 1;
    transform: translateY(-8px);
  }
}

.input-container {
  padding: 1.5rem 1rem;
  border-top: 1px solid #e9ecef;
  background: white;
}

.input-wrapper {
  display: flex;
  gap: 0.75rem;
  align-items: flex-end;
  max-width: 900px;
  margin: 0 auto;
  background: white;
  border: 2px solid #e9ecef;
  border-radius: 24px;
  padding: 0.5rem 0.75rem;
  transition: border-color 0.2s;
}

.input-wrapper:focus-within {
  border-color: #667eea;
}

.chat-input {
  flex: 1;
  border: none;
  outline: none;
  resize: none;
  font-size: 1rem;
  line-height: 1.5;
  padding: 0.5rem;
  max-height: 200px;
  overflow-y: auto;
  font-family: inherit;
}

.chat-input::placeholder {
  color: #adb5bd;
}

.send-button {
  flex-shrink: 0;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  border: none;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: transform 0.2s, opacity 0.2s;
}

.send-button:hover:not(:disabled) {
  transform: scale(1.05);
}

.send-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.send-button i {
  font-size: 0.875rem;
}

/* Scrollbar styling */
.messages-container::-webkit-scrollbar {
  width: 6px;
}

.messages-container::-webkit-scrollbar-track {
  background: transparent;
}

.messages-container::-webkit-scrollbar-thumb {
  background: #dee2e6;
  border-radius: 3px;
}

.messages-container::-webkit-scrollbar-thumb:hover {
  background: #adb5bd;
}

.chat-sidebar {
  width: 300px;
  background-color: #2d2e44;
  color: white;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
}

.chat-main {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.chat-header {
  padding: 1.5rem;
  border-bottom: 1px solid #eee;
  background-color: #fff;
}

.chat-messages {
  flex: 1;
  overflow-y: auto;
  padding: 1.5rem;
}

.chat-input-area {
  padding: 1.5rem;
  border-top: 1px solid #eee;
  background-color: #fff;
}

.list-group-item.active {
  background-color: #0d6efd !important;
}

.flex-grow-1 {
  flex-grow: 1;
}
</style>
