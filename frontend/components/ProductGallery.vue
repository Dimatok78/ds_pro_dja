<script setup lang="ts">
import type { ProductImage } from '~/types/catalog'

const props = defineProps<{ images: ProductImage[]; title: string }>()

const active = ref(0)

const activeImage = computed(() => props.images[active.value] ?? props.images[0])
</script>

<template>
  <div v-if="images.length" class="gallery">
    <div class="gallery__main">
      <img
        v-if="activeImage"
        :src="activeImage.url"
        :alt="activeImage.alt || title"
        :width="activeImage.width"
        :height="activeImage.height"
      >
    </div>

    <div v-if="images.length > 1" class="gallery__thumbs">
      <button
        v-for="(image, index) in images"
        :key="image.id"
        type="button"
        class="gallery__thumb"
        :class="{ 'gallery__thumb--active': index === active }"
        @click="active = index"
      >
        <img :src="image.url" :alt="image.alt || `${title} — фото ${index + 1}`" loading="lazy" >
      </button>
    </div>
  </div>

  <div v-else class="gallery gallery--empty">
    <span>Изображения появятся позже</span>
  </div>
</template>

<style scoped>
.gallery {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.gallery__main {
  display: flex;
  align-items: center;
  justify-content: center;
  aspect-ratio: 16 / 10;
  overflow: hidden;
  background: #14141a;
  border: 1px solid var(--border);
  border-radius: 14px;
}

.gallery__main img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

.gallery__thumbs {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.gallery__thumb {
  width: 76px;
  height: 56px;
  padding: 4px;
  cursor: pointer;
  background: #14141a;
  border: 1px solid var(--border);
  border-radius: 8px;
}

.gallery__thumb--active {
  border-color: var(--accent);
}

.gallery__thumb img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

.gallery--empty {
  align-items: center;
  justify-content: center;
  min-height: 240px;
  color: var(--muted);
  border: 1px dashed var(--border);
  border-radius: 14px;
}
</style>
