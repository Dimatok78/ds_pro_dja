<script setup lang="ts">
import type { ProductListItem } from '~/types/catalog'

const props = defineProps<{ product: ProductListItem }>()

const seriesLabel = computed(() =>
  props.product.series_name ? props.product.series_name.replace(/^Серия\s+/i, '') : '',
)
</script>

<template>
  <NuxtLink :to="`/product/${product.slug}`" class="pcard">
    <span class="pcard__img">
      <img
        v-if="product.image"
        :src="product.image.url"
        :alt="product.image.alt || product.name"
        :width="product.image.width"
        :height="product.image.height"
        loading="lazy"
        decoding="async"
      >
    </span>

    <span class="pcard__body">
      <span v-if="seriesLabel" class="pcard__tag">{{ seriesLabel }}</span>
      <span class="pcard__name">{{ product.short_name }}</span>
      <span v-if="product.product_type" class="pcard__type">{{ product.product_type }}</span>
      <span class="pcard__text">{{ product.short_description }}</span>
    </span>
  </NuxtLink>
</template>
