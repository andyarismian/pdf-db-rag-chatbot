<template>
  <div class="not-found-container">
    <div class="alert alert-warning text-center" role="alert">
      <h2 class="mb-3">404 - Page Not Found</h2>
      <p class="mb-4">The page you're looking for doesn't exist.</p>
      <router-link to="/" class="btn btn-primary">
        Back to Chat
      </router-link>
    </div>
  </div>
</template>

<script>
export default {
  name: 'NotFound',
  meta: {
    title: 'PDF Chat RAG - Page Not Found',
  },
}
</script>

<style scoped>
.not-found-container {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  background-color: #f4f5f7;
  padding: 1rem;
}

.alert {
  max-width: 500px;
  padding: 2rem;
}
</style>
