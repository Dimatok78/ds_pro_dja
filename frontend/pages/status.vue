<script setup lang="ts">
interface ServiceStatus {
  ok: boolean
  version?: string | null
  error?: string | null
}

interface HealthResponse {
  status: string
  django: string
  python: string
  debug: boolean
  database: ServiceStatus
  cache: ServiceStatus
}

const apiBase = useApiBase()

const { data, error, pending, refresh } = await useFetch<HealthResponse>('/health/', {
  baseURL: apiBase,
  key: 'health',
})

useSeoMeta({
  title: 'Состояние стека — DS ProAudio',
  robots: 'noindex',
})

const dbVersion = computed(() => shortVersion(data.value?.database?.version))
</script>

<template>
  <div class="container container--narrow">
    <h1 class="page-title">Стек запущен</h1>
    <p class="page-lead">
      Техническая страница: Django + DRF, Wagtail, PostgreSQL, Redis и Nuxt 3 с SSR.
    </p>

    <p v-if="error" class="alert">
      Не удалось получить ответ API: {{ error.message }}
      <button type="button" class="button button--small" @click="refresh()">Повторить</button>
    </p>

    <section v-else class="grid grid--status">
      <article class="card">
        <h2>Django</h2>
        <p class="value">{{ data?.django ?? '—' }}</p>
        <p class="hint">Python {{ data?.python ?? '—' }}</p>
      </article>

      <article class="card">
        <h2>PostgreSQL</h2>
        <p class="value" :class="data?.database?.ok ? 'ok' : 'error'">
          {{ data?.database?.ok ? 'подключена' : 'нет связи' }}
        </p>
        <p class="hint">{{ dbVersion }}</p>
      </article>

      <article class="card">
        <h2>Redis</h2>
        <p class="value" :class="data?.cache?.ok ? 'ok' : 'error'">
          {{ data?.cache?.ok ? 'подключён' : 'нет связи' }}
        </p>
        <p class="hint">{{ data?.cache?.error || 'кэш и очереди' }}</p>
      </article>

      <article class="card">
        <h2>Режим</h2>
        <p class="value">{{ data?.debug ? 'DEBUG' : 'production' }}</p>
        <p class="hint">SSR {{ pending ? 'загружается' : 'включён' }}</p>
      </article>
    </section>

    <p class="note">Данные приходят из API Django и уже присутствуют в исходном HTML (SSR).</p>
  </div>
</template>
