<template>
  <div id="app" class="app-wrapper">
    <router-view />
  </div>
</template>

<script>
import { useRouter } from 'vue-router'

export default {
  name: 'App',
  setup() {
    const router = useRouter()

    return {
      router,
    }
  },
}
</script>

<style scoped>
.app-wrapper {
  width: 100%;
  min-height: 100vh;
}
</style>
