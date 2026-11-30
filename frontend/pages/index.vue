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

const config = useRuntimeConfig()
const apiBase = String(import.meta.server ? config.apiServer : config.public.apiBase)

const { data, error, pending, refresh } = await useFetch<HealthResponse>('/health/', {
  baseURL: apiBase,
  key: 'health',
})

useSeoMeta({
  title: 'Стек запущен — DS ProAudio',
  description:
    'Техническая страница проверки стека DS ProAudio: Django, PostgreSQL, Redis и Nuxt 3.',
  robots: 'noindex',
})

const dbVersion = computed(() => shortVersion(data.value?.database?.version))
</script>

<template>
  <main class="page">
    <header class="header">
      <p class="brand">DS PROAUDIO</p>
      <h1>Стек запущен</h1>
      <p class="lead">
        Бэкенд Django + DRF, CMS Wagtail, PostgreSQL, Redis и фронтенд Nuxt 3
        с серверным рендерингом.
      </p>
    </header>

    <p v-if="error" class="alert">
      Не удалось получить ответ API: {{ error.message }}
      <button type="button" class="retry" @click="refresh()">Повторить</button>
    </p>

    <section v-else class="cards">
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

    <section class="links">
      <a href="/api/docs/">API (Swagger)</a>
      <a href="http://localhost:8000/cms/">CMS Wagtail</a>
      <a href="http://localhost:8000/api/v1/health/">Health-check JSON</a>
      <a href="http://localhost:8081">Adminer</a>
    </section>

    <p class="note">
      Данные на этой странице уже есть в исходном HTML — проверьте через Ctrl+U.
      Это и есть серверный рендеринг, на котором строится SEO сайта.
    </p>
  </main>
</template>
