<script setup lang="ts">
const year = new Date().getFullYear()
</script>

<template>
  <div class="site">
    <AppHeader />
    <main class="site__main">
      <slot />
    </main>
    <AppFooter :year="year" />
  </div>
</template>

<style scoped>
.site {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

.site__main {
  flex: 1;
}
</style>
