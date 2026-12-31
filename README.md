<div align="center">

# shiki glass

Тёмная стеклянная тема для [Шикимори](https://shikimori.io) и [shikimori.rip](https://shikimori.rip)

[![Версия](https://img.shields.io/github/v/release/Hikisey/shikimori-theme?label=%D0%B2%D0%B5%D1%80%D1%81%D0%B8%D1%8F&color=96b8ec)](https://github.com/Hikisey/shikimori-theme/releases)
![shikimori.io](https://img.shields.io/badge/shikimori.io-%E2%9C%93-2b2f36)
![shikimori.rip](https://img.shields.io/badge/shikimori.rip-%E2%9C%93-2b2f36)
![Телефон](https://img.shields.io/badge/%D1%82%D0%B5%D0%BB%D0%B5%D1%84%D0%BE%D0%BD-%E2%9C%93-2b2f36)

[Обновить тему](#обновление) · [Установка](#установка) · [Готовые темы](#готовые-темы) · [Цвета и обои](#цвета-обои-и-баннер) · [Помощь](#если-что-то-пошло-не-так) · [Что нового](https://github.com/Hikisey/shikimori-theme/releases)

<img src="docs/preview.webp" width="100%" alt="Тема «лунная ночь»: страница аниме на компьютере и на телефоне">

</div>

Мягкое стекло, ночные облака и лунно-голубой акцент (тема по умолчанию — «лунная ночь», ещё пять — в [готовых темах](#готовые-темы)). Одни и те же файлы работают на обоих сайтах, на компьютере и на телефоне. Цвет акцента, обои и баннер профиля меняются парой строк. Отдельно оформлены и «Итоги года» — общая страница и личные итоги пользователя.

<table>
  <tr>
    <td width="33%"><img src="docs/home.jpg" alt="Главная"><p align="center"><sub>Главная</sub></p></td>
    <td width="33%"><img src="docs/catalog.jpg" alt="Каталог с фильтром"><p align="center"><sub>Каталог</sub></p></td>
    <td width="33%"><img src="docs/profile.jpg" alt="Профиль hikisey на shikimori.io"><p align="center"><sub>Профиль</sub></p></td>
  </tr>
</table>

## Обновление

Один блок для всех шести тем на **shikimori.io** и **shikimori.rip**. Промежуточные версии можно пропустить.

1. Скопируйте **весь блок ниже** кнопкой справа над кодом.
2. Откройте **Настройки → Внешний вид сайта → Стили сайта**. Замените только четыре строки `@import` темы от `part_01.css` до `part_04.css`. Всё ниже оставьте как есть — так сохранятся ваши цвета, обои, баннер и личные стили.
3. Нажмите **Сохранить** и обновите страницу.

<!-- update:start -->

**shiki glass v2.4.7**

```css
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_01.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_02.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_03.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_04.css");
```

<!-- update:end -->

Версию смотрите в строках `@import` или внизу страницы на компьютере. Номера в комментариях и ссылках на обои менять не нужно.

<details>
<summary>У меня другое количество строк или появилась ошибка</summary>

Сохраните копию стиля и замените все импорты **только shiki glass** блоком выше. Отдельная строка с `CodeMirror_dark.css` не нужна: редактор встроен.

Если какая-то часть не загрузилась, см. [помощь](#если-что-то-пошло-не-так).
</details>

## Установка

Тема устроена просто: четыре строки `@import` в начале — это сама оболочка (стекло, кнопки, карточки, анимации), а строки под ними задают акцент, обои и баннер профиля, и их можно менять как угодно.

**Ставлю с нуля**

1. На Шикимори откройте профиль → **Настройки** → **Внешний вид сайта** → поле **Стили сайта**.
2. Выберите [готовую тему](#готовые-темы), раскройте «CSS-код темы» и скопируйте его **целиком**. Вставьте в пустое поле. По умолчанию используется [«лунная ночь»](site.css).
3. Нажмите **Сохранить** и обновите страницу.

**У меня уже есть свои стили**

Сохраните копию своих стилей. Если shiki glass ещё не установлена, вставьте [четыре строки из блока обновления](#обновление) в **самый верх** поля, над своим CSS. На shikimori.io дополнительные импорты после этих строк могут не загрузиться. Акцент, обои и баннер задаются так (обёртку `@media` не удаляйте):

```css
@media screen and (min-width: 1px) {
  html:root {
    --accent: 150, 184, 236;                     /* цвет акцента: три числа R, G, B */
    --bg-image: url("https://…/обои.webp");       /* обои на компьютере */
    --bg-image-mobile: url("https://…/обои.webp"); /* обои на телефоне */
    --profile-banner: url("https://…/баннер.webp"); /* баннер в профиле */
  }
}
```

## Готовые темы

Полный код нужен при первой установке или смене оформления. В него входят свои обои для компьютера и телефона, баннер профиля и палитра. Если хотите сохранить текущее оформление, воспользуйтесь [обновлением](#обновление).

<!-- themes:start -->

### лунная ночь (по умолчанию)

Месяц в ночных облаках, на телефоне — вороны и газетная бумага; синее стекло и лунно-голубой акцент.

<img src="themes/moon/preview.webp" width="100%" alt="лунная ночь: компьютер и телефон">

<sub>Источник: облака — автор неизвестен (Pinterest), увеличены до 4K нейросетью Real-ESRGAN; вороны — Telegram-канал [@wallpaper_hd_svstmrn](https://t.me/wallpaper_hd_svstmrn).</sub>

<details>
<summary>CSS-код темы «лунная ночь»</summary>

```css
/* shiki glass v2.4.7, тема «лунная ночь» — тема и обновления: https://github.com/Hikisey/shikimori-theme */
/* Для обновления замените только четыре строки ниже. Настройки под ними сохранятся. */
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_01.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_02.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_03.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_04.css");

/* Если какая-то из четырёх частей не загрузилась (Шикимори хранит ошибку 8 часов),
   в левом нижнем углу появится надпись с её номером. Тогда откройте
   https://shikimori.io/tests/reset_styles_cache (или shikimori.rip/tests/reset_styles_cache)
   и вставьте туда адрес этой части. Когда всё загрузилось, надписи нет. */
@media screen and (min-width: 1px) {
  html::after {
    content: var(--sg-p1, "shiki glass: не загрузилась часть 1. ") var(--sg-p2, "shiki glass: не загрузилась часть 2. ") var(--sg-p3, "shiki glass: не загрузилась часть 3. ") var(--sg-p4, "shiki glass: не загрузилась часть 4. ");
    position: fixed;
    left: 8px;
    bottom: 8px;
    z-index: 2147483647;
    max-width: calc(100vw - 16px);
    color: #ff8080;
    font: bold 12px/1.4 sans-serif;
    text-shadow: 0 1px 2px #000;
    pointer-events: none;
  }
}

/* ===================== Палитра ===================== */
/* Цвета задаются тремя числами R, G, B через запятую (без rgb()).
   Сохраните строки @media и html:root, чтобы настройки работали и на телефоне. */
@media screen and (min-width: 1px) {
  html:root {
    /* Акцент */
    --accent: 150, 184, 236;           /* главный цвет темы: ссылки, значки, подсветка; из него же кнопки и ник */
    --link: var(--accent);             /* цвет ссылок; можно задать отдельно, например 120, 170, 255 */

    /* Фон */
    --bg-image: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/moon/bg.webp");  /* обои на ПК (Шикимори всё равно загружает их через свой прокси картинок — и с //, и с https://) */
    --bg-image-mobile: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/moon/bg_m.webp");  /* обои на телефоне */
    --bg-color: 75, 95, 123;         /* цвет под обоями, пока они грузятся (средний тон обоев) */
    --bg-color-mobile: 62, 74, 92;  /* то же на телефоне */
    --bg-zoom: 1.08;                   /* приближение обоев на ПК, 1 — без зума */
    --bg-blur: 0px;                    /* размытие обоев на ПК, например 4px */
    --bg-blur-mobile: 1.5px;           /* размытие обоев на телефоне */
    --bg-dim: .4;                      /* затемнение обоев: 0 — нет, 1 — совсем тёмные; для светлых обоев — .7 */
    --profile-banner: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/moon/banner.webp");  /* баннер в профиле */
    --profile-banner-height: 300px;    /* высота баннера; картинка не растягивается, лишнее обрезается */
    --profile-banner-height-mobile: 170px; /* высота баннера на телефоне (аватар и ник ложатся на его нижний край) */
    --profile-banner-glow: .5;         /* яркость свечения под баннером (цвет берётся из картинки), 0 — выключить */
    --profile-banner-position: center; /* какую часть картинки показывать: center, top, bottom или, например, 50% 30% */

    /* Стекло (блоки, меню, окна) */
    --glass: 18, 24, 38;               /* цвет стекла; тёмные оттенки панели, меню и окон считаются из него. Чем темнее, тем лучше читается текст */
    --glass-light: 255, 255, 255;      /* рамки и блики на стекле */
    --glass-blur: 5px;                 /* размытие под стеклом (телефон, стрелки лент) */

    /* Текст */
    --text: 232, 238, 250;             /* основной текст — мягко-белый */
    --text-2: 170, 182, 204;           /* второстепенный текст и подписи */
    --text-3: 138, 150, 172;           /* приглушённый текст: даты, счётчики */
    --text-strong: 255, 255, 255;      /* самый яркий текст (заголовки карточек, текст на кнопках) */

    /* Оценки и шкалы (можно не трогать) */
    --very-high-rating: 129, 199, 132; /* очень высокая */
    --high-rating: 156, 204, 101;      /* высокая */
    --average-rating: 255, 202, 40;    /* средняя */
    --small-rating: 239, 108, 108;     /* низкая */
    --time-filled: var(--accent);      /* шкала времени: заполненная часть */
    --time-empty: 30, 38, 54;          /* шкала времени: пустая часть */
    --anime-inprocess: var(--accent);  /* аниме: смотрю (по умолчанию из акцента) */
    --anime-complete: var(--accent);   /* аниме: просмотрено */
    --manga-inprocess: var(--accent);  /* манга: читаю */
    --manga-complete: var(--accent);   /* манга: прочитано */
  }
}

/* ===================== Дополнительно ===================== */
/* Чтобы включить нужный блок, уберите знаки комментария в его начале и конце. */

/* Полупрозрачная рамка вокруг страницы: */
/*
@media (min-width: 1200px) {
  .l-page { outline: 20px solid rgba(255, 255, 255, 0.3); margin-bottom: 20px; }
}
*/

/* Вернуть всплывающие карточки с описанием при наведении на аниме (окно с крестиком):*/
/*
.tooltip { visibility: visible !important; opacity: 1 !important; pointer-events: auto !important; }
.tooltip * { visibility: inherit !important; pointer-events: auto !important; }
*/
```

</details>

### алая

Графитовое стекло и алый акцент.

<img src="themes/crimson/preview.webp" width="100%" alt="алая: компьютер и телефон">

<sub>Источник: авторы обоев и баннера неизвестны, баннер найден на Pinterest.</sub>

<details>
<summary>CSS-код темы «алая»</summary>

```css
/* shiki glass v2.4.7, тема «алая» — тема и обновления: https://github.com/Hikisey/shikimori-theme */
/* Для обновления замените только четыре строки ниже. Настройки под ними сохранятся. */
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_01.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_02.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_03.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_04.css");

/* Если какая-то из четырёх частей не загрузилась (Шикимори хранит ошибку 8 часов),
   в левом нижнем углу появится надпись с её номером. Тогда откройте
   https://shikimori.io/tests/reset_styles_cache (или shikimori.rip/tests/reset_styles_cache)
   и вставьте туда адрес этой части. Когда всё загрузилось, надписи нет. */
@media screen and (min-width: 1px) {
  html::after {
    content: var(--sg-p1, "shiki glass: не загрузилась часть 1. ") var(--sg-p2, "shiki glass: не загрузилась часть 2. ") var(--sg-p3, "shiki glass: не загрузилась часть 3. ") var(--sg-p4, "shiki glass: не загрузилась часть 4. ");
    position: fixed;
    left: 8px;
    bottom: 8px;
    z-index: 2147483647;
    max-width: calc(100vw - 16px);
    color: #ff8080;
    font: bold 12px/1.4 sans-serif;
    text-shadow: 0 1px 2px #000;
    pointer-events: none;
  }
}

/* ===================== Палитра ===================== */
/* Цвета задаются тремя числами R, G, B через запятую (без rgb()).
   Сохраните строки @media и html:root, чтобы настройки работали и на телефоне. */
@media screen and (min-width: 1px) {
  html:root {
    /* Акцент */
    --accent: 232, 108, 108;           /* главный цвет темы: ссылки, значки, подсветка; из него же кнопки и ник */
    --link: var(--accent);             /* цвет ссылок; можно задать отдельно, например 120, 170, 255 */

    /* Фон */
    --bg-image: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/crimson/bg.webp");  /* обои на ПК (Шикимори всё равно загружает их через свой прокси картинок — и с //, и с https://) */
    --bg-image-mobile: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/crimson/bg_m.webp");  /* обои на телефоне */
    --bg-color: 151, 128, 128;         /* цвет под обоями, пока они грузятся (средний тон обоев) */
    --bg-color-mobile: 167, 148, 145;  /* то же на телефоне */
    --bg-zoom: 1.08;                   /* приближение обоев на ПК, 1 — без зума */
    --bg-blur: 0px;                    /* размытие обоев на ПК, например 4px */
    --bg-blur-mobile: 1.5px;           /* размытие обоев на телефоне */
    --bg-dim: .5;                      /* затемнение обоев: 0 — нет, 1 — совсем тёмные; для светлых обоев — .7 */
    --profile-banner: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/crimson/banner.webp");  /* баннер в профиле */
    --profile-banner-height: 300px;    /* высота баннера; картинка не растягивается, лишнее обрезается */
    --profile-banner-height-mobile: 170px; /* высота баннера на телефоне (аватар и ник ложатся на его нижний край) */
    --profile-banner-glow: .5;         /* яркость свечения под баннером (цвет берётся из картинки), 0 — выключить */
    --profile-banner-position: center; /* какую часть картинки показывать: center, top, bottom или, например, 50% 30% */

    /* Стекло (блоки, меню, окна) */
    --glass: 30, 34, 42;               /* цвет стекла; тёмные оттенки панели, меню и окон считаются из него. Чем темнее, тем лучше читается текст */
    --glass-light: 255, 255, 255;      /* рамки и блики на стекле */
    --glass-blur: 5px;                 /* размытие под стеклом (телефон, стрелки лент) */

    /* Текст */
    --text: 236, 240, 247;             /* основной текст — мягко-белый */
    --text-2: 170, 178, 192;           /* второстепенный текст и подписи */
    --text-3: 140, 148, 160;           /* приглушённый текст: даты, счётчики */
    --text-strong: 255, 255, 255;      /* самый яркий текст (заголовки карточек, текст на кнопках) */

    /* Оценки и шкалы (можно не трогать) */
    --very-high-rating: 129, 199, 132; /* очень высокая */
    --high-rating: 156, 204, 101;      /* высокая */
    --average-rating: 255, 202, 40;    /* средняя */
    --small-rating: 239, 108, 108;     /* низкая */
    --time-filled: var(--accent);      /* шкала времени: заполненная часть */
    --time-empty: 34, 38, 46;          /* шкала времени: пустая часть */
    --anime-inprocess: var(--accent);  /* аниме: смотрю (по умолчанию из акцента) */
    --anime-complete: var(--accent);   /* аниме: просмотрено */
    --manga-inprocess: var(--accent);  /* манга: читаю */
    --manga-complete: var(--accent);   /* манга: прочитано */
  }
}

/* ===================== Дополнительно ===================== */
/* Чтобы включить нужный блок, уберите знаки комментария в его начале и конце. */

/* Полупрозрачная рамка вокруг страницы: */
/*
@media (min-width: 1200px) {
  .l-page { outline: 20px solid rgba(255, 255, 255, 0.3); margin-bottom: 20px; }
}
*/

/* Вернуть всплывающие карточки с описанием при наведении на аниме (окно с крестиком):*/
/*
.tooltip { visibility: visible !important; opacity: 1 !important; pointer-events: auto !important; }
.tooltip * { visibility: inherit !important; pointer-events: auto !important; }
*/
```

</details>

### неоновый квартал

Ночной квартал в неоне: тёплый тёмный фон и мятный акцент.

<img src="themes/neon/preview.webp" width="100%" alt="неоновый квартал: компьютер и телефон">

<sub>Источник: обои «Neon Shallows», автор неизвестен (найдены на Pinterest и wallpapersden.com).</sub>

<details>
<summary>CSS-код темы «неоновый квартал»</summary>

```css
/* shiki glass v2.4.7, тема «неоновый квартал» — тема и обновления: https://github.com/Hikisey/shikimori-theme */
/* Для обновления замените только четыре строки ниже. Настройки под ними сохранятся. */
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_01.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_02.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_03.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_04.css");

/* Если какая-то из четырёх частей не загрузилась (Шикимори хранит ошибку 8 часов),
   в левом нижнем углу появится надпись с её номером. Тогда откройте
   https://shikimori.io/tests/reset_styles_cache (или shikimori.rip/tests/reset_styles_cache)
   и вставьте туда адрес этой части. Когда всё загрузилось, надписи нет. */
@media screen and (min-width: 1px) {
  html::after {
    content: var(--sg-p1, "shiki glass: не загрузилась часть 1. ") var(--sg-p2, "shiki glass: не загрузилась часть 2. ") var(--sg-p3, "shiki glass: не загрузилась часть 3. ") var(--sg-p4, "shiki glass: не загрузилась часть 4. ");
    position: fixed;
    left: 8px;
    bottom: 8px;
    z-index: 2147483647;
    max-width: calc(100vw - 16px);
    color: #ff8080;
    font: bold 12px/1.4 sans-serif;
    text-shadow: 0 1px 2px #000;
    pointer-events: none;
  }
}

/* ===================== Палитра ===================== */
/* Цвета задаются тремя числами R, G, B через запятую (без rgb()).
   Сохраните строки @media и html:root, чтобы настройки работали и на телефоне. */
@media screen and (min-width: 1px) {
  html:root {
    /* Акцент */
    --accent: 96, 204, 146;           /* главный цвет темы: ссылки, значки, подсветка; из него же кнопки и ник */
    --link: var(--accent);             /* цвет ссылок; можно задать отдельно, например 120, 170, 255 */

    /* Фон */
    --bg-image: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/neon/bg.webp");  /* обои на ПК (Шикимори всё равно загружает их через свой прокси картинок — и с //, и с https://) */
    --bg-image-mobile: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/neon/bg_m.webp");  /* обои на телефоне */
    --bg-color: 34, 21, 17;         /* цвет под обоями, пока они грузятся (средний тон обоев) */
    --bg-color-mobile: 30, 20, 17;  /* то же на телефоне */
    --bg-zoom: 1.08;                   /* приближение обоев на ПК, 1 — без зума */
    --bg-blur: 2px;                    /* размытие обоев на ПК, например 4px */
    --bg-blur-mobile: 1.5px;           /* размытие обоев на телефоне */
    --bg-dim: .55;                      /* затемнение обоев: 0 — нет, 1 — совсем тёмные; для светлых обоев — .7 */
    --profile-banner: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/neon/banner.webp");  /* баннер в профиле */
    --profile-banner-height: 300px;    /* высота баннера; картинка не растягивается, лишнее обрезается */
    --profile-banner-height-mobile: 170px; /* высота баннера на телефоне (аватар и ник ложатся на его нижний край) */
    --profile-banner-glow: .5;         /* яркость свечения под баннером (цвет берётся из картинки), 0 — выключить */
    --profile-banner-position: center; /* какую часть картинки показывать: center, top, bottom или, например, 50% 30% */

    /* Стекло (блоки, меню, окна) */
    --glass: 18, 16, 17;               /* цвет стекла; тёмные оттенки панели, меню и окон считаются из него. Чем темнее, тем лучше читается текст */
    --glass-light: 255, 255, 255;      /* рамки и блики на стекле */
    --glass-blur: 5px;                 /* размытие под стеклом (телефон, стрелки лент) */

    /* Текст */
    --text: 238, 236, 234;             /* основной текст — мягко-белый */
    --text-2: 180, 174, 172;           /* второстепенный текст и подписи */
    --text-3: 146, 140, 138;           /* приглушённый текст: даты, счётчики */
    --text-strong: 255, 255, 255;      /* самый яркий текст (заголовки карточек, текст на кнопках) */

    /* Оценки и шкалы (можно не трогать) */
    --very-high-rating: 129, 199, 132; /* очень высокая */
    --high-rating: 156, 204, 101;      /* высокая */
    --average-rating: 255, 202, 40;    /* средняя */
    --small-rating: 239, 108, 108;     /* низкая */
    --time-filled: var(--accent);      /* шкала времени: заполненная часть */
    --time-empty: 34, 30, 30;          /* шкала времени: пустая часть */
    --anime-inprocess: var(--accent);  /* аниме: смотрю (по умолчанию из акцента) */
    --anime-complete: var(--accent);   /* аниме: просмотрено */
    --manga-inprocess: var(--accent);  /* манга: читаю */
    --manga-complete: var(--accent);   /* манга: прочитано */
  }
}

/* ===================== Дополнительно ===================== */
/* Чтобы включить нужный блок, уберите знаки комментария в его начале и конце. */

/* Полупрозрачная рамка вокруг страницы: */
/*
@media (min-width: 1200px) {
  .l-page { outline: 20px solid rgba(255, 255, 255, 0.3); margin-bottom: 20px; }
}
*/

/* Вернуть всплывающие карточки с описанием при наведении на аниме (окно с крестиком):*/
/*
.tooltip { visibility: visible !important; opacity: 1 !important; pointer-events: auto !important; }
.tooltip * { visibility: inherit !important; pointer-events: auto !important; }
*/
```

</details>

### туманные тории

Ворота-тории в туманном лесу: зелёное стекло и шалфейный акцент.

<img src="themes/torii/preview.webp" width="100%" alt="туманные тории: компьютер и телефон">

<sub>Источник: обои — автор неизвестен (Pinterest, Reddit «Serene Nature Torii Arch»), увеличены до 4K нейросетью Real-ESRGAN.</sub>

<details>
<summary>CSS-код темы «туманные тории»</summary>

```css
/* shiki glass v2.4.7, тема «туманные тории» — тема и обновления: https://github.com/Hikisey/shikimori-theme */
/* Для обновления замените только четыре строки ниже. Настройки под ними сохранятся. */
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_01.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_02.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_03.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_04.css");

/* Если какая-то из четырёх частей не загрузилась (Шикимори хранит ошибку 8 часов),
   в левом нижнем углу появится надпись с её номером. Тогда откройте
   https://shikimori.io/tests/reset_styles_cache (или shikimori.rip/tests/reset_styles_cache)
   и вставьте туда адрес этой части. Когда всё загрузилось, надписи нет. */
@media screen and (min-width: 1px) {
  html::after {
    content: var(--sg-p1, "shiki glass: не загрузилась часть 1. ") var(--sg-p2, "shiki glass: не загрузилась часть 2. ") var(--sg-p3, "shiki glass: не загрузилась часть 3. ") var(--sg-p4, "shiki glass: не загрузилась часть 4. ");
    position: fixed;
    left: 8px;
    bottom: 8px;
    z-index: 2147483647;
    max-width: calc(100vw - 16px);
    color: #ff8080;
    font: bold 12px/1.4 sans-serif;
    text-shadow: 0 1px 2px #000;
    pointer-events: none;
  }
}

/* ===================== Палитра ===================== */
/* Цвета задаются тремя числами R, G, B через запятую (без rgb()).
   Сохраните строки @media и html:root, чтобы настройки работали и на телефоне. */
@media screen and (min-width: 1px) {
  html:root {
    /* Акцент */
    --accent: 134, 196, 168;           /* главный цвет темы: ссылки, значки, подсветка; из него же кнопки и ник */
    --link: var(--accent);             /* цвет ссылок; можно задать отдельно, например 120, 170, 255 */

    /* Фон */
    --bg-image: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/torii/bg.webp");  /* обои на ПК (Шикимори всё равно загружает их через свой прокси картинок — и с //, и с https://) */
    --bg-image-mobile: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/torii/bg_m.webp");  /* обои на телефоне */
    --bg-color: 54, 94, 80;         /* цвет под обоями, пока они грузятся (средний тон обоев) */
    --bg-color-mobile: 48, 86, 72;  /* то же на телефоне */
    --bg-zoom: 1.08;                   /* приближение обоев на ПК, 1 — без зума */
    --bg-blur: 0px;                    /* размытие обоев на ПК, например 4px */
    --bg-blur-mobile: 1.5px;           /* размытие обоев на телефоне */
    --bg-dim: .45;                      /* затемнение обоев: 0 — нет, 1 — совсем тёмные; для светлых обоев — .7 */
    --profile-banner: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/torii/banner.webp");  /* баннер в профиле */
    --profile-banner-height: 300px;    /* высота баннера; картинка не растягивается, лишнее обрезается */
    --profile-banner-height-mobile: 170px; /* высота баннера на телефоне (аватар и ник ложатся на его нижний край) */
    --profile-banner-glow: .5;         /* яркость свечения под баннером (цвет берётся из картинки), 0 — выключить */
    --profile-banner-position: center; /* какую часть картинки показывать: center, top, bottom или, например, 50% 30% */

    /* Стекло (блоки, меню, окна) */
    --glass: 16, 26, 24;               /* цвет стекла; тёмные оттенки панели, меню и окон считаются из него. Чем темнее, тем лучше читается текст */
    --glass-light: 255, 255, 255;      /* рамки и блики на стекле */
    --glass-blur: 5px;                 /* размытие под стеклом (телефон, стрелки лент) */

    /* Текст */
    --text: 234, 242, 238;             /* основной текст — мягко-белый */
    --text-2: 172, 188, 182;           /* второстепенный текст и подписи */
    --text-3: 140, 156, 150;           /* приглушённый текст: даты, счётчики */
    --text-strong: 255, 255, 255;      /* самый яркий текст (заголовки карточек, текст на кнопках) */

    /* Оценки и шкалы (можно не трогать) */
    --very-high-rating: 129, 199, 132; /* очень высокая */
    --high-rating: 156, 204, 101;      /* высокая */
    --average-rating: 255, 202, 40;    /* средняя */
    --small-rating: 239, 108, 108;     /* низкая */
    --time-filled: var(--accent);      /* шкала времени: заполненная часть */
    --time-empty: 28, 40, 37;          /* шкала времени: пустая часть */
    --anime-inprocess: var(--accent);  /* аниме: смотрю (по умолчанию из акцента) */
    --anime-complete: var(--accent);   /* аниме: просмотрено */
    --manga-inprocess: var(--accent);  /* манга: читаю */
    --manga-complete: var(--accent);   /* манга: прочитано */
  }
}

/* ===================== Дополнительно ===================== */
/* Чтобы включить нужный блок, уберите знаки комментария в его начале и конце. */

/* Полупрозрачная рамка вокруг страницы: */
/*
@media (min-width: 1200px) {
  .l-page { outline: 20px solid rgba(255, 255, 255, 0.3); margin-bottom: 20px; }
}
*/

/* Вернуть всплывающие карточки с описанием при наведении на аниме (окно с крестиком):*/
/*
.tooltip { visibility: visible !important; opacity: 1 !important; pointer-events: auto !important; }
.tooltip * { visibility: inherit !important; pointer-events: auto !important; }
*/
```

</details>

### туманное озеро

Пагоды у туманного озера: графитовое стекло и серо-бирюзовый акцент.

<img src="themes/lake/preview.webp" width="100%" alt="туманное озеро: компьютер и телефон">

<sub>Источник: обои — qbuer (Midjourney), увеличены до 4K нейросетью Real-ESRGAN.</sub>

<details>
<summary>CSS-код темы «туманное озеро»</summary>

```css
/* shiki glass v2.4.7, тема «туманное озеро» — тема и обновления: https://github.com/Hikisey/shikimori-theme */
/* Для обновления замените только четыре строки ниже. Настройки под ними сохранятся. */
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_01.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_02.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_03.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_04.css");

/* Если какая-то из четырёх частей не загрузилась (Шикимори хранит ошибку 8 часов),
   в левом нижнем углу появится надпись с её номером. Тогда откройте
   https://shikimori.io/tests/reset_styles_cache (или shikimori.rip/tests/reset_styles_cache)
   и вставьте туда адрес этой части. Когда всё загрузилось, надписи нет. */
@media screen and (min-width: 1px) {
  html::after {
    content: var(--sg-p1, "shiki glass: не загрузилась часть 1. ") var(--sg-p2, "shiki glass: не загрузилась часть 2. ") var(--sg-p3, "shiki glass: не загрузилась часть 3. ") var(--sg-p4, "shiki glass: не загрузилась часть 4. ");
    position: fixed;
    left: 8px;
    bottom: 8px;
    z-index: 2147483647;
    max-width: calc(100vw - 16px);
    color: #ff8080;
    font: bold 12px/1.4 sans-serif;
    text-shadow: 0 1px 2px #000;
    pointer-events: none;
  }
}

/* ===================== Палитра ===================== */
/* Цвета задаются тремя числами R, G, B через запятую (без rgb()).
   Сохраните строки @media и html:root, чтобы настройки работали и на телефоне. */
@media screen and (min-width: 1px) {
  html:root {
    /* Акцент */
    --accent: 156, 186, 196;           /* главный цвет темы: ссылки, значки, подсветка; из него же кнопки и ник */
    --link: var(--accent);             /* цвет ссылок; можно задать отдельно, например 120, 170, 255 */

    /* Фон */
    --bg-image: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/lake/bg.webp");  /* обои на ПК (Шикимори всё равно загружает их через свой прокси картинок — и с //, и с https://) */
    --bg-image-mobile: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/lake/bg_m.webp");  /* обои на телефоне */
    --bg-color: 93, 98, 99;         /* цвет под обоями, пока они грузятся (средний тон обоев) */
    --bg-color-mobile: 93, 98, 99;  /* то же на телефоне */
    --bg-zoom: 1.08;                   /* приближение обоев на ПК, 1 — без зума */
    --bg-blur: 0px;                    /* размытие обоев на ПК, например 4px */
    --bg-blur-mobile: 1.5px;           /* размытие обоев на телефоне */
    --bg-dim: .5;                      /* затемнение обоев: 0 — нет, 1 — совсем тёмные; для светлых обоев — .7 */
    --profile-banner: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/lake/banner.webp");  /* баннер в профиле */
    --profile-banner-height: 300px;    /* высота баннера; картинка не растягивается, лишнее обрезается */
    --profile-banner-height-mobile: 170px; /* высота баннера на телефоне (аватар и ник ложатся на его нижний край) */
    --profile-banner-glow: .5;         /* яркость свечения под баннером (цвет берётся из картинки), 0 — выключить */
    --profile-banner-position: center; /* какую часть картинки показывать: center, top, bottom или, например, 50% 30% */

    /* Стекло (блоки, меню, окна) */
    --glass: 22, 24, 27;               /* цвет стекла; тёмные оттенки панели, меню и окон считаются из него. Чем темнее, тем лучше читается текст */
    --glass-light: 255, 255, 255;      /* рамки и блики на стекле */
    --glass-blur: 5px;                 /* размытие под стеклом (телефон, стрелки лент) */

    /* Текст */
    --text: 236, 238, 238;             /* основной текст — мягко-белый */
    --text-2: 176, 180, 182;           /* второстепенный текст и подписи */
    --text-3: 144, 148, 150;           /* приглушённый текст: даты, счётчики */
    --text-strong: 255, 255, 255;      /* самый яркий текст (заголовки карточек, текст на кнопках) */

    /* Оценки и шкалы (можно не трогать) */
    --very-high-rating: 129, 199, 132; /* очень высокая */
    --high-rating: 156, 204, 101;      /* высокая */
    --average-rating: 255, 202, 40;    /* средняя */
    --small-rating: 239, 108, 108;     /* низкая */
    --time-filled: var(--accent);      /* шкала времени: заполненная часть */
    --time-empty: 34, 37, 40;          /* шкала времени: пустая часть */
    --anime-inprocess: var(--accent);  /* аниме: смотрю (по умолчанию из акцента) */
    --anime-complete: var(--accent);   /* аниме: просмотрено */
    --manga-inprocess: var(--accent);  /* манга: читаю */
    --manga-complete: var(--accent);   /* манга: прочитано */
  }
}

/* ===================== Дополнительно ===================== */
/* Чтобы включить нужный блок, уберите знаки комментария в его начале и конце. */

/* Полупрозрачная рамка вокруг страницы: */
/*
@media (min-width: 1200px) {
  .l-page { outline: 20px solid rgba(255, 255, 255, 0.3); margin-bottom: 20px; }
}
*/

/* Вернуть всплывающие карточки с описанием при наведении на аниме (окно с крестиком):*/
/*
.tooltip { visibility: visible !important; opacity: 1 !important; pointer-events: auto !important; }
.tooltip * { visibility: inherit !important; pointer-events: auto !important; }
*/
```

</details>

### фиолетовое небо

Фиолетовое ночное небо и баннер «Пурпурные облака»: фиолетовое стекло и сиреневый акцент.

<img src="themes/purple/preview.webp" width="100%" alt="фиолетовое небо: компьютер и телефон">

<sub>Источник: обои «Sublime purple night sky» — Vincentiu Solomon, баннер «Purple and pink cloudy sky» — Jeremy Bishop (оба Unsplash, CC0).</sub>

<details>
<summary>CSS-код темы «фиолетовое небо»</summary>

```css
/* shiki glass v2.4.7, тема «фиолетовое небо» — тема и обновления: https://github.com/Hikisey/shikimori-theme */
/* Для обновления замените только четыре строки ниже. Настройки под ними сохранятся. */
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_01.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_02.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_03.css");
@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/css/part_04.css");

/* Если какая-то из четырёх частей не загрузилась (Шикимори хранит ошибку 8 часов),
   в левом нижнем углу появится надпись с её номером. Тогда откройте
   https://shikimori.io/tests/reset_styles_cache (или shikimori.rip/tests/reset_styles_cache)
   и вставьте туда адрес этой части. Когда всё загрузилось, надписи нет. */
@media screen and (min-width: 1px) {
  html::after {
    content: var(--sg-p1, "shiki glass: не загрузилась часть 1. ") var(--sg-p2, "shiki glass: не загрузилась часть 2. ") var(--sg-p3, "shiki glass: не загрузилась часть 3. ") var(--sg-p4, "shiki glass: не загрузилась часть 4. ");
    position: fixed;
    left: 8px;
    bottom: 8px;
    z-index: 2147483647;
    max-width: calc(100vw - 16px);
    color: #ff8080;
    font: bold 12px/1.4 sans-serif;
    text-shadow: 0 1px 2px #000;
    pointer-events: none;
  }
}

/* ===================== Палитра ===================== */
/* Цвета задаются тремя числами R, G, B через запятую (без rgb()).
   Сохраните строки @media и html:root, чтобы настройки работали и на телефоне. */
@media screen and (min-width: 1px) {
  html:root {
    /* Акцент */
    --accent: 186, 122, 255;           /* главный цвет темы: ссылки, значки, подсветка; из него же кнопки и ник */
    --link: var(--accent);             /* цвет ссылок; можно задать отдельно, например 120, 170, 255 */

    /* Фон */
    --bg-image: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/purple/bg.webp");  /* обои на ПК (Шикимори всё равно загружает их через свой прокси картинок — и с //, и с https://) */
    --bg-image-mobile: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/purple/bg_m.webp");  /* обои на телефоне */
    --bg-color: 64, 30, 66;         /* цвет под обоями, пока они грузятся (средний тон обоев) */
    --bg-color-mobile: 62, 32, 64;  /* то же на телефоне */
    --bg-zoom: 1.08;                   /* приближение обоев на ПК, 1 — без зума */
    --bg-blur: 2px;                    /* размытие обоев на ПК, например 4px */
    --bg-blur-mobile: 1.5px;           /* размытие обоев на телефоне */
    --bg-dim: .38;                      /* затемнение обоев: 0 — нет, 1 — совсем тёмные; для светлых обоев — .7 */
    --profile-banner: url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/v2.4.7/themes/purple/banner.webp");  /* баннер в профиле */
    --profile-banner-height: 300px;    /* высота баннера; картинка не растягивается, лишнее обрезается */
    --profile-banner-height-mobile: 170px; /* высота баннера на телефоне (аватар и ник ложатся на его нижний край) */
    --profile-banner-glow: .5;         /* яркость свечения под баннером (цвет берётся из картинки), 0 — выключить */
    --profile-banner-position: center; /* какую часть картинки показывать: center, top, bottom или, например, 50% 30% */

    /* Стекло (блоки, меню, окна) */
    --glass: 30, 18, 40;               /* цвет стекла; тёмные оттенки панели, меню и окон считаются из него. Чем темнее, тем лучше читается текст */
    --glass-light: 255, 255, 255;      /* рамки и блики на стекле */
    --glass-blur: 8px;                 /* размытие под стеклом (телефон, стрелки лент) */

    /* Текст */
    --text: 240, 236, 247;             /* основной текст — мягко-белый */
    --text-2: 178, 168, 196;           /* второстепенный текст и подписи */
    --text-3: 140, 148, 160;           /* приглушённый текст: даты, счётчики */
    --text-strong: 255, 255, 255;      /* самый яркий текст (заголовки карточек, текст на кнопках) */

    /* Оценки и шкалы (можно не трогать) */
    --very-high-rating: 129, 199, 132; /* очень высокая */
    --high-rating: 156, 204, 101;      /* высокая */
    --average-rating: 255, 202, 40;    /* средняя */
    --small-rating: 239, 108, 108;     /* низкая */
    --time-filled: var(--accent);      /* шкала времени: заполненная часть */
    --time-empty: 34, 38, 46;          /* шкала времени: пустая часть */
    --anime-inprocess: var(--accent);  /* аниме: смотрю (по умолчанию из акцента) */
    --anime-complete: var(--accent);   /* аниме: просмотрено */
    --manga-inprocess: var(--accent);  /* манга: читаю */
    --manga-complete: var(--accent);   /* манга: прочитано */
  }
}

/* ===================== Дополнительно ===================== */
/* Чтобы включить нужный блок, уберите знаки комментария в его начале и конце. */

/* Полупрозрачная рамка вокруг страницы: */
/*
@media (min-width: 1200px) {
  .l-page { outline: 20px solid rgba(255, 255, 255, 0.3); margin-bottom: 20px; }
}
*/

/* Вернуть всплывающие карточки с описанием при наведении на аниме (окно с крестиком):*/
/*
.tooltip { visibility: visible !important; opacity: 1 !important; pointer-events: auto !important; }
.tooltip * { visibility: inherit !important; pointer-events: auto !important; }
*/
```

</details>

<!-- themes:end -->

## Цвета, обои и баннер

По умолчанию установлена «лунная ночь». В любой готовой теме найдите блок **«Палитра»**. Чтобы перекрасить кнопки, ссылки, ник и подсветку, обычно достаточно поменять `--accent`. Цвет задаётся тремя числами через запятую, например `150, 184, 236`.

Сохраните первые две строки блока (`@media` и `html:root`), чтобы настройки работали и на телефоне.

| Переменная | Что меняет |
| --- | --- |
| `--accent` | главный цвет: ссылки, кнопки, ник, подсветка |
| `--link` | только ссылки, если нужен отдельный цвет |
| `--bg-image` / `--bg-image-mobile` | обои на компьютере / на телефоне |
| `--bg-color` / `--bg-color-mobile` | цвет под обоями, пока они загружаются |
| `--bg-zoom` | приближение обоев, когда курсор на странице: `1.08` — на 8%, `1` — без движения |
| `--bg-dim` | затемнение обоев: `0` — без затемнения, `1` — совсем тёмные |
| `--bg-blur` / `--bg-blur-mobile` | размытие обоев на компьютере / на телефоне |
| `--profile-banner` | картинка-баннер над профилем |
| `--profile-banner-height` | высота баннера на компьютере |
| `--glass` | цвет стеклянных блоков, меню и окон; чем темнее, тем лучше читается текст |
| `--glass-blur` | сила размытия под стеклом |
| `--text` | основной текст |
| `--text-2` | подписи и второстепенный текст |

Чтобы заменить обои или баннер, вставьте прямую ссылку на картинку между кавычками в `url("…")`. Для светлых обоев попробуйте `--bg-dim: .7;`, чтобы текст было легче читать. На iPhone размытие стекла фиксировано.

> [!WARNING]
> В ссылке на свою картинку не должно быть символа `@`, иначе Шикимори её не покажет.

## Если что-то пошло не так

**Страница 404.** На страницах ошибок Шикимори не загружает стили из настроек аккаунта. Для оформления «лунная ночь» можно установить отдельный [стиль для Stylus](https://raw.githubusercontent.com/Hikisey/shikimori-theme/main/extras/shiki-glass-404.user.css): откройте ссылку в браузере с расширением Stylus и нажмите «Установить стиль». В поле «Стили сайта» его вставлять не нужно. На `.io` оформление также применяется к страницам ошибок с таким же шаблоном.

<details>
<summary><b>Тема не загрузилась или осталась старая</b></summary>
<br>

Обновите страницу с очисткой кеша (<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd>). Если Шикимори пишет «Не удалось импортировать», откройте [сброс кеша стилей](https://shikimori.io/tests/reset_styles_cache) (на rip — [shikimori.rip/tests/reset_styles_cache](https://shikimori.rip/tests/reset_styles_cache)), вставьте туда ссылку из сообщения, сохраните стиль ещё раз и обновите страницу.

Если в левом нижнем углу видна красная надпись «shiki glass: не загрузилась часть N», сбросьте кеш для ссылки `part_0N.css` из вашего стиля так же, как выше.
</details>

<details>
<summary><b>На телефоне цвета не изменились, а на компьютере всё в порядке</b></summary>
<br>

Проверьте, что вокруг ваших настроек остались строки `@media screen and (min-width: 1px)` и `html:root`, как в примере.
</details>

<details>
<summary><b>Свои обои или баннер не видны</b></summary>
<br>

Уберите из ссылки символ `@` и сохраните стиль снова.
</details>

<details>
<summary><b>Картинки избранного в профиле размытые</b></summary>
<br>

В профиле → **Настройки** → **Профиль** включите галочку **«Улучшить качество картинок избранного в профиле»** и сохраните. Без неё сайт отдаёт миниатюры 60×94, а тема показывает карточки крупнее — они растягиваются и мылятся. С галочкой сайт отдаёт `preview` 160×226 (на 2x — `preview_2x` 320×452), и карточки остаются чёткими.
</details>

Клуб shiki glass: [shikimori.io](https://shikimori.io/clubs/6471-shiki-glass-tema-dlya-shikimori) · [shikimori.rip](https://shikimori.rip/clubs/50056-shiki-glass-tema-dlya-shikimori)

Баги и предложения: [shikimori.io](https://shikimori.io/clubs/6471-shiki-glass-tema-dlya-shikimori/topics/651802-bagi-i-predlozheniya) · [shikimori.rip](https://shikimori.rip/clubs/50056-shiki-glass-tema-dlya-shikimori/topics/5017626-bagi-i-predlozheniya)

[Устройство темы и сборка](docs/ARCHITECTURE.md)

## Благодарности

Основа темы: [E-design](https://github.com/ed-main) от [ed-main](https://github.com/ed-main).

Обои готовых тем: «туманное озеро» — qbuer (Midjourney); «лунная ночь» на телефоне — Telegram-канал [@wallpaper_hd_svstmrn](https://t.me/wallpaper_hd_svstmrn); «фиолетовое небо» — Vincentiu Solomon и Jeremy Bishop (Unsplash, [CC0](https://creativecommons.org/publicdomain/zero/1.0/)); авторы остальных неизвестны (найдены на Pinterest), источники — в описании каждой темы. Маленькие картинки увеличены до 4K нейросетью [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) (BSD-3-Clause).

Тёмный редактор кода в настройках стиля: тема «material» для [CodeMirror](https://github.com/codemirror/codemirror5) (MIT) от [Mattia Astorino](https://github.com/equinusocio), в версии [css-club](https://css-club.web.app/css/CodeMirror_dark.css) под редактор Шикимори; встроена в тему как `src/vendor/codemirror-dark.css`.
