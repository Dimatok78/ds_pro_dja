export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  devtools: { enabled: false },

  // SSR обязателен: требования к SEO — п. 6.12 ТЗ
  ssr: true,

  modules: ['@pinia/nuxt', '@nuxt/eslint'],

  experimental: {
    // В dev-режиме манифест приложения конфликтует с Vite (#app-manifest).
    // На SSR и навигацию не влияет: данные запрашиваются через API.
    appManifest: false,
  },

  app: {
    head: {
      link: [
        // Шрифты и стили перенесены из макета
        { rel: 'stylesheet', href: '/fonts/fonts.css' },
      ],
      script: [
        { src: '/js/mnav.js', defer: true },
        { src: '/js/navbot.js', defer: true },
        { src: '/js/cookie.js', defer: true },
        { src: '/js/home-inline.js', defer: true },
      ],
    },
  },

  css: [
    '~/assets/css/mockup-base.css',
    '~/assets/css/mnav.css',
    '~/assets/css/footer.css',
    '~/assets/css/base.css',
  ],

  runtimeConfig: {
    // Внутренний адрес API для серверного рендеринга (внутри Docker-сети)
    apiServer: process.env.NUXT_API_SERVER || 'http://web:8000/api/v1',
    public: {
      // Адрес для браузера: тот же домен, запросы проксируются на Django
      apiBase: '/api/v1',
    },
  },

  vite: {
    server: {
      // В разработке /api проксируется на Django, как в продакшене через Nginx
      proxy: {
        '/api': {
          target: process.env.NUXT_API_TARGET || 'http://web:8000',
          changeOrigin: true,
        },
        // Медиа и документы Wagtail тоже живут на Django
        '/media': {
          target: process.env.NUXT_API_TARGET || 'http://web:8000',
          changeOrigin: true,
        },
        '/documents': {
          target: process.env.NUXT_API_TARGET || 'http://web:8000',
          changeOrigin: true,
        },
      },
      // Нужно для работы HMR при монтировании папки с Windows
      watch: { usePolling: true, interval: 400 },
    },
  },

  typescript: { strict: true },
})
