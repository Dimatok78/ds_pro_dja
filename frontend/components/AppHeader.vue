<template>
  <header class="hd">
    <div class="hd__row">
      <div class="hd__left">
        <a class="hd__gisp" href="/catalog" aria-label="ГИСП">
          <img :src="'/assets/gisp-mark.svg'" alt="Знак ГИСП">
        </a>

        <nav class="hd__nav">
          <NuxtLink to="/catalog" class="hd__link">Продукция</NuxtLink>
          <span class="hd__soon">Применение</span>
          <span class="hd__soon">Техподдержка</span>
          <span class="hd__soon">Клиентам</span>
        </nav>
      </div>

      <NuxtLink to="/" class="hd__logo" aria-label="DS PROAUDIO — на главную">
        <img :src="'/assets/logo.png'" alt="DS PROAUDIO">
      </NuxtLink>

      <div class="hd__right">
        <span class="hd__soon">Технологии</span>
        <span class="hd__pill">Партнёр</span>
      </div>
    </div>
  </header>
</template>
