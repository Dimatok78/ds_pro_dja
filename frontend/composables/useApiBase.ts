/**
 * Базовый адрес API: на сервере — внутренний адрес Django,
 * в браузере — тот же домен, запросы проксируются на бэкенд.
 */
export function useApiBase(): string {
  const config = useRuntimeConfig()
  return String(import.meta.server ? config.apiServer : config.public.apiBase)
}
