<script setup lang="ts">
defineProps<{ year: number }>()
</script>

<template>
  <footer class="ft">
    <div class="wrap">
      <div class="ft__top">
        <div class="ft__brand">
          <img :src="'/assets/logo.png'" alt="DS PROAUDIO">
          <p class="ft__tag">Российский производитель концертной акустики полного цикла.</p>
        </div>

        <div>
          <div class="ft__h">Каталог</div>
          <NuxtLink to="/catalog" class="ft__phone">Вся продукция</NuxtLink>
        </div>

        <div>
          <div class="ft__h">Контакты</div>
          <a class="ft__phone" href="tel:+74951501238">+7 495 150-12-38</a>
          <a class="ft__mail" href="mailto:info@ds-proaudio.ru">info@ds-proaudio.ru</a>
        </div>
      </div>

      <div class="ft__bottom">
        <span>© {{ year }} DS PROAUDIO</span>
        <span>Москва, Остаповский проезд, д. 3с8</span>
      </div>
    </div>
  </footer>
</template>
