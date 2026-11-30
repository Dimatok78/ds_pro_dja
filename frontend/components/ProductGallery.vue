<script setup lang="ts">
import type { ProductImage } from '~/types/catalog'

const props = defineProps<{ images: ProductImage[]; title: string }>()

const active = ref(0)
const activeImage = computed(() => props.images[active.value] ?? props.images[0])
</script>

<template>
  <div v-if="images.length">
    <div class="pd__img">
      <img
        v-if="activeImage"
        :src="activeImage.url"
        :alt="activeImage.alt || title"
        :width="activeImage.width"
        :height="activeImage.height"
      >
    </div>

    <div v-if="images.length > 1" class="pd__thumbs">
      <button
        v-for="(image, index) in images"
        :key="image.id"
        type="button"
        class="pd__thumb"
        :class="{ 'pd__thumb--active': index === active }"
        @click="active = index"
      >
        <img :src="image.url" :alt="image.alt || `${title} — фото ${index + 1}`" loading="lazy">
      </button>
    </div>
  </div>

  <div v-else class="pd__img">
    <span class="muted">Изображения появятся позже</span>
  </div>
</template>
