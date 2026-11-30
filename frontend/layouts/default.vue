<script setup lang="ts">
const route = useRoute()
const menuOpen = ref(route.query.menu === '1')
</script>

<template>
  <div class="site">
    <AppHeader @open="menuOpen = true" />
    <MegaMenu :open="menuOpen" @close="menuOpen = false" />
    <main class="site__main">
      <slot />
    </main>
    <AppFooter />
  </div>
</template>
