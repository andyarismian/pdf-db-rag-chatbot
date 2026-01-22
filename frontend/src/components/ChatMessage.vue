<template>
  <div class="message-item mb-3">
    <div :class="['message', role]">
      <p class="mb-0 small">{{ content }}</p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ChatMessage',
  props: {
    role: {
      type: String,
      required: true,
      validator: (value) => ['user', 'bot'].includes(value),
    },
    content: {
      type: String,
      required: true,
    },
  },
}
</script>

<style scoped>
.message-item {
  display: flex;
  margin-bottom: 0.75rem;
}

.message {
  padding: 0.75rem 1rem;
  border-radius: 0.5rem;
  max-width: 70%;
  word-wrap: break-word;
}

.message.user {
  background-color: #0d6efd;
  color: white;
  margin-left: auto;
}

.message.bot {
  background-color: #f8f9fa;
  color: #212529;
}

.text {
  margin: 0;
  font-size: 0.875rem;
}
</style>
