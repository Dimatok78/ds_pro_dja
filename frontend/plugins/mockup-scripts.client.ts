/**
 * Подключение оригинальных скриптов макета.
 * Логика меню, мобильной навигации и cookie-баннера берётся из макета как есть —
 * скрипты навешивают обработчики на уже отрендеренную разметку.
 */
export default defineNuxtPlugin(() => {
  const files = ['/js/mnav.js', '/js/navbot.js', '/js/cookie.js']

  function loadScript(src: string): Promise<void> {
    return new Promise((resolve) => {
      const script = document.createElement('script')
      script.src = src
      script.defer = true
      script.onload = () => resolve()
      script.onerror = () => resolve()
      document.body.appendChild(script)
    })
  }

  onNuxtReady(async () => {
    for (const file of files) {
      await loadScript(file)
    }
  })
})
