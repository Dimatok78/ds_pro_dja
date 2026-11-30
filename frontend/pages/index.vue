<script setup lang="ts">
import type { Category, Paginated } from '~/types/catalog'

const apiBase = useApiBase()

const { data: categories } = await useFetch<Paginated<Category>>('/categories/', {
  baseURL: apiBase,
  key: 'home-categories',
})

const facts = [
  { num: '01', title: 'Собственное производство', text: 'Полный цикл: от разработки до сборки' },
  { num: '02', title: 'Более 30 лет опыта', text: 'Исследования и инженерия звука' },
  { num: '03', title: 'Реестровое оборудование', text: 'ГИСП и сертификация' },
  { num: '04', title: 'Центр документации', text: 'Руководства и даташиты по каждой модели' },
]

useSeoMeta({
  title: 'DS PROAUDIO — профессиональная акустика российского производства',
  description:
    'Линейные массивы, точечные источники звука, звуковые колонны, сценические мониторы и усилители мощности DS PROAUDIO.',
})
</script>

<template>
  <div>
    <section class="hero">
      <img class="hero__img" :src="'/assets/hero-poster.jpg'" alt="">
      <div class="wrap hero__inner">
        <p class="hero__kicker">Российский производитель профессионального звукового оборудования</p>
        <h1>Всё настоящее</h1>
        <p class="hero__lead">единство инженерии и искусства</p>
        <div class="hero__actions">
          <NuxtLink to="/catalog" class="btn">Модельный ряд</NuxtLink>
          <NuxtLink to="/catalog" class="btn btn--ghost">Найти поставщика</NuxtLink>
        </div>
      </div>
    </section>

    <section class="facts">
      <div class="wrap facts__row">
        <article v-for="fact in facts" :key="fact.num" class="fact">
          <span class="fact__num">{{ fact.num }}</span>
          <h3 class="fact__title">{{ fact.title }}</h3>
          <p class="fact__text">{{ fact.text }}</p>
        </article>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section__head">
          <h2 class="section__title">Каталог</h2>
          <NuxtLink to="/catalog" class="section__link">Все категории →</NuxtLink>
        </div>

        <div v-if="categories?.results.length" class="cat-grid">
          <CategoryCard
            v-for="category in categories.results"
            :key="category.slug"
            :category="category"
          />
        </div>
        <p v-else class="muted">Каталог временно недоступен.</p>
      </div>
    </section>
  </div>
</template>
