<script setup lang="ts">
import type { Category, Paginated } from '~/types/catalog'

const apiBase = useApiBase()

const { data: categories } = await useFetch<Paginated<Category>>('/categories/', {
  baseURL: apiBase,
  key: 'home-categories',
})

useSeoMeta({
  title: 'DS PROAUDIO — профессиональная акустика российского производства',
  description:
    'Линейные массивы, точечные источники звука, звуковые колонны, сценические мониторы и усилители мощности DS PROAUDIO.',
})
</script>

<template>
  <div class="container">
    <section class="hero">
      <p class="hero__eyebrow">Профессиональная акустика</p>
      <h1 class="hero__title">Звук, рассчитанный на площадку</h1>
      <p class="hero__text">
        Линейные массивы, точечные источники, звуковые колонны, мониторы и усилители
        для концертных залов, стадионов, храмов, HoReCa и корпоративных пространств.
      </p>
      <NuxtLink to="/catalog" class="button">Смотреть каталог</NuxtLink>
    </section>

    <section class="section">
      <div class="section__head">
        <h2 class="section__title">Каталог</h2>
        <NuxtLink to="/catalog" class="section__link">Все категории →</NuxtLink>
      </div>

      <div v-if="categories?.results.length" class="grid grid--categories">
        <CategoryCard
          v-for="category in categories.results"
          :key="category.slug"
          :category="category"
        />
      </div>
      <p v-else class="muted">Каталог временно недоступен.</p>
    </section>
  </div>
</template>
