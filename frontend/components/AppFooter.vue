<script setup lang="ts">
defineProps<{ year: number }>()
</script>

<template>
  <footer class="footer">
    <div class="footer__inner">
      <span>© {{ year }} DS PROAUDIO</span>
      <span class="footer__note">Профессиональная акустика российского производства</span>
    </div>
  </footer>
</template>

<style scoped>
.footer {
  border-top: 1px solid var(--border);
  margin-top: 64px;
}

.footer__inner {
  display: flex;
  flex-wrap: wrap;
  gap: 12px 24px;
  justify-content: space-between;
  max-width: 1200px;
  margin: 0 auto;
  padding: 24px 20px;
  font-size: 13px;
  color: var(--muted);
}

.footer__note {
  opacity: 0.7;
}
</style>
