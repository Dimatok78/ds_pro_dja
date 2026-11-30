<script setup lang="ts">
const props = defineProps<{
  error: { statusCode?: number; statusMessage?: string; message?: string }
}>()

const isNotFound = computed(() => (props.error.statusCode ?? 500) === 404)

function goHome() {
  clearError({ redirect: '/' })
}

function reload() {
  window.location.reload()
}
</script>

<template>
  <div class="container container--narrow error-page">
    <p class="error-page__code">{{ error.statusCode ?? 500 }}</p>
    <h1 class="page-title">
      {{ isNotFound ? 'Страница не найдена' : 'Сервис временно недоступен' }}
    </h1>
    <p class="page-lead">
      {{
        error.statusMessage ||
        (isNotFound
          ? 'Проверьте адрес или вернитесь в каталог.'
          : 'Каталог не отвечает. Попробуйте обновить страницу через минуту.')
      }}
    </p>

    <div class="error-page__actions">
      <button type="button" class="button" @click="goHome">На главную</button>
      <button v-if="!isNotFound" type="button" class="button button--ghost" @click="reload">
        Обновить
      </button>
    </div>
  </div>
</template>

<style scoped>
.error-page__actions {
  display: flex;
  gap: 12px;
}
</style>
