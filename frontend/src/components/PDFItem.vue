<template>
  <button
    type="button"
    class="list-group-item list-group-item-action bg-light d-flex justify-content-between align-items-center"
  >
    <div class="flex-grow-1 text-start">
      <div class="small mb-1">{{ filename }}</div>
      <small class="text-muted">{{ pages }} pages</small>
    </div>
    <button
      @click.stop="$emit('delete')"
      type="button"
      class="btn btn-sm btn-link text-danger p-0"
    >
      ×
    </button>
  </button>
</template>

<script>
export default {
  name: 'PDFItem',
  props: {
    filename: {
      type: String,
      required: true,
    },
    pages: {
      type: Number,
      required: true,
    },
  },
  emits: ['delete'],
}
</script>

<style scoped>
.list-group-item {
  border: 1px solid #dee2e6;
  padding: 0.75rem;
  margin-bottom: 0.5rem;
}

.list-group-item:hover {
  background-color: #f8f9fa;
}
</style>
