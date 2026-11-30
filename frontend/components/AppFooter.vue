<template>
<footer class="dsf">
    <div class="dsf-wrap">
      <!-- верхняя полоса: о компании, контакты (ds-proaudio.ru/contacts), помощник -->
      <div class="dsf-top">
        <div class="dsf-brand">
          <img class="dsf-logo" src="/assets/ed4decb6b5a70b43cdf0d482d0b1e26e.png" alt="DS PROAUDIO">
          <p class="dsf-tag">Российский производитель концертной акустики полного цикла.</p>
        </div>
        <div class="dsf-contacts">
          <div class="dsf-h">Контакты</div>
          <a class="dsf-phone" href="tel:+74951501238">+7 495 150-12-38</a>
          <a class="dsf-mail" href="mailto:info@ds-proaudio.ru">info@ds-proaudio.ru</a>
          <div class="dsf-addr"><b>Офис и сервисный центр</b>Москва, Остаповский проезд, д. 3с8</div>
          <div class="dsf-addr"><b>Сервисный центр</b>Санкт-Петербург, ул. Парковая, 4Д</div>
          <div class="dsf-hours">Пн–Пт, 10:00–19:00 (МСК)</div>
        </div>
        <div id="dsFootBot" class="dsf-bot" aria-label="Помощник DS PROAUDIO">
          <div class="dsf-bot-head"><span class="dsf-bot-ava"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/><path d="M9 10.5h.01M12 10.5h.01M15 10.5h.01" stroke-width="2.6" stroke-linecap="round"/></svg></span><span>Помощник DS PROAUDIO<span class="dsf-bot-sub">Ответит сразу, менеджер — в рабочее время</span></span></div>
          <div class="dsf-bot-log" aria-live="polite"><div class="dsf-msg b">Здравствуйте! Перезвонить вам или помочь чем-то ещё?</div></div>
          <div class="dsf-chips">
            <button type="button" class="dsf-chip main" data-dsf="call">Перезвоните мне</button>
            <button type="button" class="dsf-chip" data-dsf="pick">Подобрать оборудование</button>
            <button type="button" class="dsf-chip" data-dsf="price">Узнать цены</button>
            <button type="button" class="dsf-chip" data-dsf="buy">Где купить</button>
            <button type="button" class="dsf-chip" data-dsf="service">Сервис и гарантия</button>
          </div>
          <form class="dsf-ask"><input type="text" placeholder="Или задайте вопрос…" aria-label="Вопрос помощнику"><button type="submit" aria-label="Отправить">→</button></form>
        </div>
      </div>

      <!-- колонки ссылок: состав прежний -->
      <nav class="dsf-cols" aria-label="Разделы сайта">
        <div class="dsf-col">
          <a href="/catalog" class="ft-heading">Продукция</a>
              <a href="#" class="ft-item">Линейные массивы</a>
              <a href="#" class="ft-item">Массивы с фиксированными углами</a>
              <a href="#" class="ft-item">Звуковые колонны</a>
              <a href="#" class="ft-item">Точечные источники звука</a>
              <a href="#" class="ft-item">Сценические мониторы</a>
              <a href="#" class="ft-item">Компактные комплекты</a>
              <a href="#" class="ft-item">Реестровое оборудование</a>
              <a href="#" class="ft-item">Всепогодные системы</a>
              <a href="#" class="ft-item">Усилители</a>
              <a href="#" class="ft-item">Аксессуары</a>
              <a href="https://ds-proaudio.ru/upload/ds-proaudio-catalog_files/DS_Proaudio_catalog_2025_web.pdf" target="_blank" rel="noopener" class="ft-bold">Каталог PDF</a>
        </div>
        <div class="dsf-col">
          <a href="#" class="ft-heading">Применение</a>
              <a href="#" class="ft-bold">Отзывы</a>
              <a href="#" class="ft-bold" style="margin-bottom:2px;">Портфолио</a>
              <a href="#" class="ft-item">Культура и искусство</a>
              <a href="#" class="ft-item">Образование и наука</a>
              <a href="#" class="ft-item">Спорт и массовые мероприятия</a>
              <a href="#" class="ft-item">Корпоративный сектор</a>
              <a href="#" class="ft-item">Ресторанный и гостиничный бизнес</a>
              <a href="#" class="ft-item">Религиозные учреждения</a>
              <a href="#" class="ft-item">Индустрия развлечений</a>
              <a href="#" class="ft-item" style="font-weight:700;">Прокат</a>
        </div>
        <div class="dsf-col">
          <a href="/" class="ft-heading">Главная</a>
              <a href="#" class="ft-item">История</a>
              <a href="#" class="ft-item">Философия</a>
              <a href="#" class="ft-item">Лица компании</a>
              <a href="#" class="ft-item">Компания в цифрах</a>
              <a href="#" class="ft-item">Наше производство</a>
              <details class="tech-dd">
                <summary class="ft-item" title="Показать список технологий"><a href="#" class="tech-go" title="Раздел «Технологии»">Технологии</a><span class="tech-chev" aria-hidden="true">▼</span></summary>
                <div class="tech-list">
                  <a href="#" class="ft-item-long">Риггинг без пинов<span class="ft-sub">(массивы TAURA, ERA)</span></a><a href="#" class="ft-item-long">CLICK-CLACK<span class="ft-sub">(углы на земле, TAURA)</span></a>
                  <a href="#" class="ft-item-long">Коаксиальные массивы<span class="ft-sub">(ERA, TAURA 10)</span></a>
                  <a href="#" class="ft-item-long">Горизонтальное сложение<span class="ft-sub">(TAURA 8, PLR, STL)</span></a>
                  <a href="#" class="ft-item-long">Двухполосный элемент<span class="ft-sub">(массив TAURA 8)</span></a>
                  <a href="#" class="ft-item-long">Трёхполосный элемент<span class="ft-sub">(массив TAURA 10)</span></a>
          <a href="#" class="ft-item-long">Кардиоидный сабвуфер<span class="ft-sub">(TAURA C-Sub 18)</span></a>
                  <a href="#" class="ft-item-long">Коаксиальные динамики<span class="ft-sub">(серии CX, MCX)</span></a>
                  <a href="#" class="ft-item">Звуковые катушки на ребро в замке</a>
                </div>
              </details>
              <a href="#" class="ft-item">Блог</a>
              <a href="#" class="ft-item">Контакты</a>
        </div>
        <div class="dsf-col">
          <a href="#" class="ft-heading">Техподдержка</a>
              <a href="#" class="ft-item">Обучение, семинары</a>
              <a href="#" class="ft-item-long">Центр документации<span class="ft-sub">(скачать файлы EASE CAD)</span></a>
              <a href="#" class="ft-item-long">Приложение для акустических расчётов</a>
              <a href="#" class="ft-item-long">Программа для управления DSP</a>
              <a href="#" class="ft-item">Гарантия и сервис</a>
        </div>
        <div class="dsf-col">
          <a href="#" class="ft-heading">Клиентам</a>
              <a href="#" class="ft-item">Посетить шоу-рум</a>
              <a href="#" class="ft-item">Запросить выездную демонстрацию</a>
              <a href="#" class="ft-item">Запросить консультацию по объекту</a>
              <a href="#" class="ft-item">Узнать цены</a>
              <a href="#" class="ft-item">Где купить</a>
              <a href="#" class="ft-item">Срок поставки</a>
        </div>
        <div class="dsf-col dsf-reach">
          <a href="#" class="ft-heading" style="text-align:center;">Кабинет партнёра</a>
          <div class="dsf-social"><a href="#dsf-bot" aria-label="Написать в чат помощнику" title="Чат"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg></a><a href="https://vk.com/ds_proaudio" target="_blank" rel="noopener" aria-label="DS PROAUDIO во ВКонтакте" title="ВКонтакте">ВК</a><a href="https://t.me/dsproaudio" target="_blank" rel="noopener" aria-label="DS PROAUDIO в Telegram" title="Telegram">ТГ</a><a href="https://max.ru/id7702801847_biz" target="_blank" rel="noopener" aria-label="DS PROAUDIO в MAX" title="MAX">MAX</a><a href="mailto:info@ds-proaudio.ru" aria-label="Написать на info@ds-proaudio.ru" title="E-mail"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/></svg></a><a href="tel:+74951501238" aria-label="Позвонить +7 495 150-12-38" title="Позвонить"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.62 10.79a15.05 15.05 0 0 0 6.59 6.59l2.2-2.2a1 1 0 0 1 1.02-.24c1.12.37 2.32.57 3.57.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1C10.61 21 3 13.39 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1.02l-2.2 2.2z"/></svg></a></div>
        <div class="dsf-files" aria-label="Файлы для проектов"><span class="dsf-files-b"><a class="dsf-gisp" href="#" aria-label="ГИСП — госучреждениям" title="Оборудование в реестре ГИСП"><img src="/assets/gisp-mark-dark.svg" alt="Знак ГИСП"></a><a href="./docs.html?g=gll" title="GLL — файлы для EASE">GLL</a><a href="./docs.html?g=dwg" title="CAD — чертежи DWG">CAD</a><a href="./docs.html?g=man" title="PDF — инструкции и паспорта">PDF</a></span></div>
        </div>
      </nav>

      <div class="dsf-bottom">
        <span>© DS PROAUDIO, 2026</span>
        <span class="dsf-doc"><a href="#">Согласие на обработку персональных данных</a><a href="#">Политика обработки персональных данных</a></span>
      </div>
      <div class="dsf-legal">
        <p>Все ресурсы сайта, включая (но не ограничиваясь) текстовую, графическую, фотографическую и видео информацию, структуру, дизайн и оформление страниц, доменное имя, фирменное наименование являются объектами авторского права и прав на интеллектуальную собственность, защищены российским законодательством и международными соглашениями об охране авторских прав.</p>
        <p>Запрещается любое использование содержания страниц и контента данного сайта на других площадках без предварительного согласия правообладателя. Запрещаются любые иные действия, в результате которых у пользователей Интернета может сложиться впечатление, что представленные материалы не имеют отношения к сайту.</p>
        <p>Информация о продукции не является публичной офертой.</p>
        <p>Счёт на оплату формируется официальным представителем компании после уточнения всех параметров заказа.</p>
        <p>Производитель оставляет за собой право изменять внешний вид, технические характеристики, описания товара без предварительного уведомления.</p>
      </div>
    </div>
  </footer>
</template>
