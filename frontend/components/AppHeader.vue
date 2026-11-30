<template>
<header style="position:fixed;top:0;left:0;right:0;z-index:60;width:100%;background:rgba(10,10,11,.82);border-bottom:1px solid rgba(255,255,255,.10);">
    <div class="ds-row" style="height:74px;align-items:center;">

      <div style="display:flex;justify-content:flex-start;">
        <a href="#" aria-label="ГИСП — госучреждениям" style="display:flex;align-items:center;">
          <img src="/assets/gisp-mark-dark.svg" alt="Знак ГИСП" style="height:34px;width:34px;border-radius:0;object-fit:contain;">
        </a>
      </div>
      <div style="display:flex;justify-content:flex-start;">
        <a href="/catalog" class="nav-trigger">Продукция</a>
      </div>
      <div style="display:flex;justify-content:flex-start;">
        <a href="#" class="nav-trigger">Применение</a>
      </div>

      <!-- горизонтальный логотип по центру строки меню — тоже пункт меню (раскрывает «DS PROAUDIO»); без рамки; увеличен до доминирующего размера -->
      <!-- при открытии страницы: сначала надпись «Живи Музыкой!», затем она растворяется, и на её месте проявляется логотип DS PROAUDIO -->
      <div style="display:flex;justify-content:center;">
        <a href="/" aria-label="DS PROAUDIO — на главную" style="display:block;position:relative;height:32px;width:145px;">
          <img src="/assets/3d4dfaf79132674a05fc4f9379ace7c9.png" alt="DS PROAUDIO" data-intro style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);height:48px;width:auto;transition:opacity .6s ease;opacity:1;">
          <img src="/assets/ed4decb6b5a70b43cdf0d482d0b1e26e.png" alt="DS PROAUDIO" data-logo style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);height:30px;width:auto;filter:invert(1) brightness(1.4);transition:opacity .6s ease;opacity:0;">
        </a>
      </div>

      <div style="display:flex;justify-content:flex-end;">
        <a href="#" class="nav-trigger">Техподдержка</a>
      </div>
      <div style="display:flex;justify-content:flex-end;">
        <a href="#" class="nav-trigger">Клиентам</a>
      </div>

      <div style="display:flex;justify-content:flex-end;align-items:center;">
        <a href="#" class="cab-pill" aria-label="Кабинет партнёра" title="Кабинет партнёра"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h4a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-4"/><path d="M10 16l4-4-4-4M14 12H4"/></svg><span>Партнёрам</span></a>
      </div>

    </div>
    <button type="button" class="hdr-menu-btn" data-mm-toggle aria-haspopup="true" aria-expanded="false">Меню</button>
</header>
</template>
