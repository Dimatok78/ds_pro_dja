<script setup lang="ts">
defineProps<{ open: boolean }>()
defineEmits<{ close: [] }>()
</script>

<template>
<div v-show="open" class="mm-overlay" style="position:fixed;top:74px;left:0;right:0;bottom:0;background:rgba(10,10,11,.92);overflow-y:auto;z-index:55;display:flex;flex-direction:column;">
        <div class="ds-row" style="padding-top:56px;flex:1 0 auto;">

          <!-- ГИСП: колонка прижата к левому краю меню (первая в ряду), пункты центрированы относительно пункта «ГИСП» -->
          <div style="display:flex;flex-direction:column;align-items:flex-start;gap:32px;padding-top:6px;">
            <a class="mm-lang" href="#" hreflang="en" lang="en" title="English version"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg><span>EN</span></a>
            <a href="#" data-mm-close class="mm-item" style="font-weight:400;color:#F5F5F5;">GLL</a>
            <a href="#" data-mm-close class="mm-item" style="font-weight:400;color:#F5F5F5;">CAD</a>
            <a href="#" data-mm-close class="mm-item" style="font-weight:400;color:#F5F5F5;">PDF</a>
          </div>

          <!-- ПРОДУКЦИЯ: по левому краю пункта «ПРОДУКЦИЯ» -->
          <div style="display:flex;flex-direction:column;align-items:flex-start;gap:15px;text-align:left;">
            <a href="#" data-mm-close class="mm-item">Линейные массивы</a>
            <a href="#" data-mm-close class="mm-item">Массивы с фиксированными углами</a>
            <a href="#" data-mm-close class="mm-item">Звуковые колонны</a>
            <a href="#" data-mm-close class="mm-item">Точечные источники звука</a>
            <a href="#" data-mm-close class="mm-item">Сценические мониторы</a>
            <a href="#" data-mm-close class="mm-item">Компактные комплекты</a>
            <a href="#" data-mm-close class="mm-item">Реестровое оборудование</a>
            <a href="#" data-mm-close class="mm-item">Всепогодные системы</a>
            <a href="#" data-mm-close class="mm-item">Усилители</a>
            <a href="#" data-mm-close class="mm-item">Аксессуары</a>
            <a href="https://ds-proaudio.ru/upload/ds-proaudio-catalog_files/DS_Proaudio_catalog_2025_web.pdf" target="_blank" rel="noopener" data-mm-close class="mm-bold">Каталог PDF</a>
          </div>

          <!-- ПРИМЕНЕНИЕ: по левому краю пункта «ПРИМЕНЕНИЕ» -->
          <div style="display:flex;flex-direction:column;align-items:flex-start;gap:15px;text-align:left;">
            <a href="#" data-mm-close class="mm-bold">Отзывы</a>
            <a href="#" data-mm-close class="mm-bold" style="margin-bottom:2px;">Портфолио</a>
            <a href="#" data-mm-close class="mm-item">Культура и искусство</a>
            <a href="#" data-mm-close class="mm-item">Образование и наука</a>
            <a href="#" data-mm-close class="mm-item">Спорт и массовые мероприятия</a>
            <a href="#" data-mm-close class="mm-item">Корпоративный сектор</a>
            <a href="#" data-mm-close class="mm-item">Ресторанный и гостиничный бизнес</a>
            <a href="#" data-mm-close class="mm-item">Религиозные учреждения</a>
            <a href="#" data-mm-close class="mm-item">Индустрия развлечений</a>
            <a href="#" data-mm-close class="mm-item" style="font-weight:500;">Прокат</a>
          </div>

          <!-- DS PROAUDIO (компания): по центру горизонтального логотипа в строке меню -->
          <div style="display:flex;flex-direction:column;align-items:center;gap:15px;text-align:center;padding-top:6px;">
            <a href="#" data-mm-close class="mm-item">История</a>
            <a href="#" data-mm-close class="mm-item">Философия</a>
            <a href="#" data-mm-close class="mm-item">Лица компании</a>
            <a href="#" data-mm-close class="mm-item">Компания в цифрах</a>
            <a href="#" data-mm-close class="mm-item">Наше производство</a>
            <details class="tech-dd">
              <summary class="mm-item" title="Показать список технологий"><a href="#" class="tech-go" title="Раздел «Технологии»">Технологии</a><span class="tech-chev" aria-hidden="true">▼</span></summary>
              <div class="tech-list">
                <a href="#" data-mm-close class="mm-item-long">Риггинг без пинов<span class="mm-sub">(массивы TAURA, ERA)</span></a><a href="#" data-mm-close class="mm-item-long">CLICK-CLACK<span class="mm-sub">(углы на земле, TAURA)</span></a>
                <a href="#" data-mm-close class="mm-item-long">Коаксиальные массивы<span class="mm-sub">(ERA, TAURA 10)</span></a>
                <a href="#" data-mm-close class="mm-item-long">Горизонтальное сложение<span class="mm-sub">(TAURA 8, PLR, STL)</span></a>
                <a href="#" data-mm-close class="mm-item-long">Кардиоидный сабвуфер<span class="mm-sub">(TAURA C-Sub 18)</span></a>
                <a href="#" data-mm-close class="mm-item-long">Коаксиальные динамики<span class="mm-sub">(серии CX, MCX)</span></a>
                <a href="#" data-mm-close class="mm-item">Звуковые катушки на ребро в замке</a>
              </div>
            </details>
            <a href="#" data-mm-close class="mm-item">Блог</a>
            <a href="#" data-mm-close class="mm-item">Контакты</a>
          </div>

          <!-- ПОДДЕРЖКА: по правому краю пункта «ПОДДЕРЖКА» -->
          <div style="display:flex;flex-direction:column;align-items:flex-end;gap:17px;text-align:right;">
            <a href="#" data-mm-close class="mm-item">Обучение, семинары</a>
            <a href="#" data-mm-close class="mm-item-long">Центр документации<span class="mm-sub">(скачать файлы EASE CAD)</span></a>
            <a href="#" data-mm-close class="mm-item-long">Приложение для акустических расчётов</a>
            <a href="#" data-mm-close class="mm-item-long">Программа для управления DSP</a>
            <a href="#" data-mm-close class="mm-item">Гарантия и сервис</a>
          </div>

          <!-- КЛИЕНТАМ: по правому краю пункта «КЛИЕНТАМ» -->
          <div style="display:flex;flex-direction:column;align-items:flex-end;gap:15px;text-align:right;">
            <a href="#" data-mm-close class="mm-item">Посетить шоу-рум</a>
            <a href="#" data-mm-close class="mm-item">Запросить выездную демонстрацию</a>
            <a href="#" data-mm-close class="mm-item">Запросить консультацию по объекту</a>
            <a href="#" data-mm-close class="mm-item">Узнать цены</a>
            <a href="#" data-mm-close class="mm-item">Где купить</a>
            <a href="#" data-mm-close class="mm-item">Срок поставки</a>
          </div>

          <!-- «сообщение» / ВК / ТГ / «письмо»: по центру ru|eng -->
          <div style="display:flex;flex-direction:column;align-items:flex-end;gap:20px;">
            <a href="#dsf-bot" data-mm-close aria-label="Написать в чат" style="font-size:17px;color:#FAFAFA;">💬</a>
            <a href="https://vk.com/ds_proaudio" target="_blank" rel="noopener" data-mm-close class="mm-bold">ВК</a>
            <a href="https://t.me/dsproaudio" target="_blank" rel="noopener" data-mm-close class="mm-bold">ТГ</a>
            <a href="#contact" data-mm-close aria-label="Написать нам" style="font-size:17px;color:#FAFAFA;">✉</a>
            <a href="tel:+74951501238" data-mm-close aria-label="Позвонить нам" style="font-size:17px;color:#FAFAFA;display:inline-flex;"><svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" style="display:block;"><path d="M6.62 10.79a15.05 15.05 0 0 0 6.59 6.59l2.2-2.2a1 1 0 0 1 1.02-.24c1.12.37 2.32.57 3.57.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1C10.61 21 3 13.39 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1.02l-2.2 2.2z"/></svg></a>
          </div>

        </div>

        <!-- крестик закрытия — в самом низу выпадающего меню, по центру всей ширины (референс mercedes-benz.com) -->
        <div style="flex:0 0 auto;display:flex;justify-content:center;padding:28px 0 34px;">
          <button type="button" data-mm-close aria-label="Закрыть меню" class="mm-close"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M2 2l10 10M12 2L2 12"/></svg><span>Закрыть меню</span></button>
        </div>
      <button type="button" class="mm-close" @click="$emit('close')" style="align-self:center;margin:24px 0 40px;">Закрыть меню</button>
      </div>
</template>
