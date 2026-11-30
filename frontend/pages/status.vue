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

const { data, error, refresh } = await useFetch<HealthResponse>('/health/', {
  baseURL: apiBase,
  key: 'health',
})

useSeoMeta({ title: 'Состояние стека — DS ProAudio', robots: 'noindex' })

const dbVersion = computed(() => shortVersion(data.value?.database?.version))
</script>

<template>
  <div class="wrap">
    <header class="page-head">
      <p class="page-head__kicker">Служебное</p>
      <h1>Состояние стека</h1>
      <p class="page-head__lead">
        Django {{ data?.django ?? '—' }}, Python {{ data?.python ?? '—' }}, PostgreSQL {{ dbVersion }}.
      </p>
    </header>

    <p v-if="error" class="muted">
      API не отвечает: {{ error.message }}
      <button type="button" class="btn btn--dark" @click="refresh()">Повторить</button>
    </p>

    <ul v-else>
      <li>Django: {{ data?.django }}</li>
      <li>PostgreSQL: {{ data?.database?.ok ? 'подключена' : 'нет связи' }} ({{ dbVersion }})</li>
      <li>Redis: {{ data?.cache?.ok ? 'подключён' : 'нет связи' }}</li>
      <li>Режим: {{ data?.debug ? 'DEBUG' : 'production' }}</li>
    </ul>
  </div>
</template>
