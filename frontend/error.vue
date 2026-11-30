<script setup lang="ts">
const props = defineProps<{
  error: { statusCode?: number; statusMessage?: string; message?: string }
}>()

const isNotFound = computed(() => (props.error.statusCode ?? 500) === 404)

function goHome() {
  clearError({ redirect: '/' })
}
</script>

<template>
  <div class="wrap">
    <div class="error-page">
      <p class="error-page__code">{{ error.statusCode ?? 500 }}</p>
      <h1 class="page-head__title">
        {{ isNotFound ? 'Страница не найдена' : 'Сервис временно недоступен' }}
      </h1>
      <p class="muted">
        {{
          error.statusMessage ||
          (isNotFound ? 'Проверьте адрес или вернитесь в каталог.' : 'Попробуйте позже.')
        }}
      </p>
      <p><button type="button" class="btn btn--dark" @click="goHome">На главную</button></p>
    </div>
  </div>
</template>
