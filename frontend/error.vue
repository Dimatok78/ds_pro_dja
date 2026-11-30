<script setup lang="ts">
defineProps<{
  error: { statusCode?: number; statusMessage?: string; message?: string }
}>()

function goHome() {
  clearError({ redirect: '/' })
}
</script>

<template>
  <div class="container container--narrow error-page">
    <p class="error-page__code">{{ error.statusCode ?? 500 }}</p>
    <h1 class="page-title">
      {{ error.statusCode === 404 ? 'Страница не найдена' : 'Что-то пошло не так' }}
    </h1>
    <p class="page-lead">
      {{ error.statusMessage || 'Попробуйте вернуться в каталог или на главную.' }}
    </p>
    <button type="button" class="button" @click="goHome">На главную</button>
  </div>
</template>
