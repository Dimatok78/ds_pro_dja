<template>
  <header class="header">
    <div class="header__inner">
      <NuxtLink to="/" class="header__logo">DS PROAUDIO</NuxtLink>

      <nav class="header__nav">
        <NuxtLink to="/catalog" class="header__link">Каталог</NuxtLink>
      </nav>
    </div>
  </header>
</template>

<style scoped>
.header {
  position: sticky;
  top: 0;
  z-index: 10;
  background: rgba(17, 17, 20, 0.92);
  border-bottom: 1px solid var(--border);
  backdrop-filter: blur(8px);
}

.header__inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  max-width: 1200px;
  margin: 0 auto;
  padding: 18px 20px;
}

.header__logo {
  font-size: 15px;
  font-weight: 700;
  letter-spacing: 0.14em;
  color: var(--text);
  text-decoration: none;
}

.header__nav {
  display: flex;
  gap: 24px;
}

.header__link {
  font-size: 14px;
  color: var(--muted);
  text-decoration: none;
  transition: color 0.15s ease;
}

.header__link:hover,
.header__link.router-link-active {
  color: var(--accent);
}
</style>
