#!/usr/bin/env python3
"""Темы-варианты: themes/<slug>/site.css собирается из корневого site.css (тот же текст, импорты и
комментарии) с заменой значений палитры. Запускать после каждого изменения site.css и при выпуске
(после замены версии в site.css): python3 tools/build_themes.py
Из тех же импортов и палитр собираются README и описания клубов на .io и .rip.
Палитру темы по умолчанию (DEFAULT) скрипт пишет и в сам корневой site.css. Скриншот темы — preview.webp
(компьютер и телефон одной картинкой, tools/preview_pair.py).
Обои темы лежат рядом (bg.webp ≤3840, bg_m.webp 1080×1920) и подключаются с raw.githubusercontent.com по тегу
версии из site.css (без @ в адресе), баннер профиля — banner.webp 2400×600 (широкий кадр тех же обоев, 4:1 под шапку 1200×300, чёткий на 4K)."""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Тема по умолчанию (корневой site.css) — «лунная ночь» (с v1.7.21). Её значения build_themes.py пишет и в
# корневой site.css, и в themes/moon/site.css. Прежняя алая тема — themes/crimson/.
DEFAULT = "moon"
CLUBS = {
    "docs/club-io.bbcode": "https://shikimori.io/clubs/6471-shiki-glass-tema-dlya-shikimori/topics/651802-bagi-i-predlozheniya",
    "docs/club.bbcode": "https://shikimori.rip/clubs/50056-shiki-glass-tema-dlya-shikimori/topics/5017626-bagi-i-predlozheniya",
}

# Полная палитра, от которой считаются все темы (значения прежней алой темы по умолчанию).
# У каждой темы ниже — только отличия; в site.css темы пишутся все переменные из BASE.
BASE = {
    "accent": "232, 108, 108", "bg-color": "151, 128, 128", "bg-color-mobile": "167, 148, 145",
    "bg-zoom": "1.08", "bg-blur": "0px", "bg-blur-mobile": "1.5px", "bg-dim": ".5",
    "profile-banner-position": "center",
    "glass": "30, 34, 42", "glass-blur": "5px",
    "text": "236, 240, 247", "text-2": "170, 178, 192", "text-3": "140, 148, 160",
    "time-empty": "34, 38, 46",
}

# описание и источник обоев — для раздела «Готовые темы» в README
DESC = {
    "moon": ("месяц в ночных облаках, на телефоне — вороны и газетная бумага; синее стекло и лунно-голубой акцент.",
             "облака — автор неизвестен (Pinterest), увеличены до 4K нейросетью Real-ESRGAN; вороны — Telegram-канал [@wallpaper_hd_svstmrn](https://t.me/wallpaper_hd_svstmrn)."),
    "crimson": ("графитовое стекло и алый акцент.",
                "авторы обоев и баннера неизвестны, баннер найден на Pinterest."),
    "neon": ("ночной квартал в неоне: тёплый тёмный фон и мятный акцент.",
             "обои «Neon Shallows», автор неизвестен (найдены на Pinterest и wallpapersden.com)."),
    "torii": ("ворота-тории в туманном лесу: зелёное стекло и шалфейный акцент.",
              "обои — автор неизвестен (Pinterest, Reddit «Serene Nature Torii Arch»), увеличены до 4K нейросетью Real-ESRGAN."),
    "lake": ("пагоды у туманного озера: графитовое стекло и серо-бирюзовый акцент.",
             "обои — qbuer (Midjourney), увеличены до 4K нейросетью Real-ESRGAN."),
    "purple": ("фиолетовое ночное небо и баннер «Пурпурные облака»: фиолетовое стекло и сиреневый акцент.",
               "обои «Sublime purple night sky» — Vincentiu Solomon, баннер «Purple and pink cloudy sky» — Jeremy Bishop (оба Unsplash, CC0)."),
}

THEMES = {
    "moon": ("лунная ночь", {
        "accent": "150, 184, 236", "bg-color": "75, 95, 123", "bg-color-mobile": "62, 74, 92",
        "bg-dim": ".4",
        "glass": "18, 24, 38", "text": "232, 238, 250", "text-2": "170, 182, 204", "text-3": "138, 150, 172",
        "time-empty": "30, 38, 54",
    }),
    "crimson": ("алая", {}),
    "neon": ("неоновый квартал", {
        "accent": "96, 204, 146", "bg-color": "34, 21, 17", "bg-color-mobile": "30, 20, 17",
        "bg-blur": "2px", "bg-dim": ".55",
        "glass": "18, 16, 17", "text": "238, 236, 234", "text-2": "180, 174, 172", "text-3": "146, 140, 138",
        "time-empty": "34, 30, 30",
    }),
    "torii": ("туманные тории", {
        "accent": "134, 196, 168", "bg-color": "54, 94, 80", "bg-color-mobile": "48, 86, 72",
        "bg-dim": ".45",
        "glass": "16, 26, 24", "text": "234, 242, 238", "text-2": "172, 188, 182", "text-3": "140, 156, 150",
        "time-empty": "28, 40, 37",
    }),
    "lake": ("туманное озеро", {
        "accent": "156, 186, 196", "bg-color": "93, 98, 99", "bg-color-mobile": "93, 98, 99",
        "glass": "22, 24, 27", "text": "236, 238, 238", "text-2": "176, 180, 182", "text-3": "144, 148, 150",
        "time-empty": "34, 37, 40",
    }),
    "purple": ("фиолетовое небо", {
        "accent": "186, 122, 255", "bg-color": "64, 30, 66", "bg-color-mobile": "62, 32, 64",
        "bg-blur": "2px", "bg-dim": ".38", "glass": "30, 18, 40", "glass-blur": "8px",
        "text": "240, 236, 247", "text-2": "178, 168, 196",
    }),
}


def values(slug, ver):
    # с тегом версии, но без «@» (jsDelivr пишет тег через @, а Шикимори не показывает картинки с @ в адресе)
    cdn = f"https://raw.githubusercontent.com/Hikisey/shikimori-theme/{ver}/themes/{slug}"
    v = dict(BASE)
    v.update(THEMES[slug][1])
    v["bg-image"] = f'url("{cdn}/bg.webp")'
    v["bg-image-mobile"] = f'url("{cdn}/bg_m.webp")'
    v["profile-banner"] = f'url("{cdn}/banner.webp")'
    return v


def apply(s, v):
    for k, val in v.items():
        s, n = re.subn(r"(\n    --%s: )[^;]*;" % re.escape(k), lambda m: m.group(1) + val + ";", s, count=1)
        if n != 1:
            sys.exit(f"нет переменной --{k} в site.css")
    return s


def update_info(site):
    """Версия в заголовке, в четырёх импортах и в подвале должна совпадать."""
    footer = (ROOT / "src/layout/footer.css").read_text(encoding="utf-8")
    version = re.search(r'--theme-version:\s*"(\d+\.\d+\.\d+)"', footer)
    if not version:
        sys.exit("Проверьте --theme-version в src/layout/footer.css: ожидается X.Y.Z.")
    ver = "v" + version.group(1)
    imports = re.findall(r"^\s*(@import\b[^\n]+)", re.sub(r"/\*.*?\*/", "", site, flags=re.S), re.M)
    expected = [
        f'@import url("https://raw.githubusercontent.com/Hikisey/shikimori-theme/{ver}/css/part_{i:02d}.css");'
        for i in range(1, 5)
    ]
    if imports != expected or not site.startswith(f"/* shiki glass {ver} —"):
        sys.exit(f"Проверьте site.css: ожидаются заголовок {ver} и четыре импорта {ver} по порядку.")
    return ver, "\n".join(imports)


def main():
    path = ROOT / "site.css"
    site = path.read_text(encoding="utf-8")
    ver, imports = update_info(site)
    # корневой site.css = тема по умолчанию
    site = apply(site, values(DEFAULT, ver))
    path.write_text(site, encoding="utf-8")
    print("site.css: палитра темы по умолчанию —", THEMES[DEFAULT][0])
    styles = {}
    for slug, (name, _) in THEMES.items():
        s = apply(site, values(slug, ver))
        s = s.replace("/* shiki glass " + ver + " —", f"/* shiki glass {ver}, тема «{name}» —", 1)
        out = ROOT / "themes" / slug / "site.css"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(s, encoding="utf-8")
        styles[slug] = s.rstrip("\n")
        print(out.relative_to(ROOT), len(s.encode()), "байт")
    guide = readme(ver, imports, styles)
    for filename, topic in CLUBS.items():
        (ROOT / filename).write_text(club(ver, imports, styles, guide, topic), encoding="utf-8")
        print(f"{filename}: описание для вставки в клуб")


def readme(ver, imports, styles):
    """Обновление одним блоком и отдельный раздел для первой установки."""
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    for section in ("update", "themes"):
        start, end = f"<!-- {section}:start -->", f"<!-- {section}:end -->"
        if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
            sys.exit(f"Проверьте метки раздела {section} в README.md")
    a, b = "<!-- update:start -->", "<!-- update:end -->"
    block = f"{a}\n\n**shiki glass {ver}**\n\n```css\n{imports}\n```\n\n"
    text = text[:text.index(a)] + block + text[text.index(b):]
    a, b = "<!-- themes:start -->", "<!-- themes:end -->"
    out = [a, ""]
    for slug in THEMES:
        name = THEMES[slug][0]
        desc, src = DESC[slug]
        title = name + (" (по умолчанию)" if slug == DEFAULT else "")
        out += [
            f"### {title}",
            "",
            desc[0].upper() + desc[1:],
            "",
            # компьютер и телефон — одной картинкой (tools/preview_pair.py): одинаковой высоты
            # и в одном масштабе и на компьютере, и в мобильном GitHub
            f'<img src="themes/{slug}/preview.webp" width="100%" alt="{name}: компьютер и телефон">',
            "",
            f"<sub>Источник: {src}</sub>",
            "",
            "<details>",
            f"<summary>CSS-код темы «{name}»</summary>",
            "",
            "```css",
            styles[slug],
            "```",
            "",
            "</details>",
            "",
        ]
    out.append(b)
    i, j = text.index(a), text.index(b) + len(b)
    text = text[:i] + "\n".join(out) + text[j:]
    guide = palette_guide(text)
    path.write_text(text, encoding="utf-8")
    print("README.md: обновлены инструкции и готовые темы")
    return guide


def palette_guide(text):
    """Шикимори не разбирает [table]. Превращаем таблицу README в список для телефона."""
    section = text.partition("## Цвета, обои и баннер\n")[2].partition("\n## ")[0]
    intro, _, table = section.partition("| Переменная | Что меняет |")
    rows = re.findall(r"^\| (`--[^|]+) \| ([^|]+) \|$", table, re.M)
    if not rows or len(rows) != table.count("\n| `--"):
        sys.exit("Проверьте таблицу «Цвета, обои и баннер» в README.md")
    def bb(s):
        return re.sub(r"`([^`]+)`|\*\*([^*]+)\*\*", lambda m: f"[b]{m[1] or m[2]}[/b]", s.strip())
    items = "\n".join(f"{bb(key)} — {bb(desc)}" for key, desc in rows)
    tips = table.split("\n\n", 1)[1].replace("> [!WARNING]\n> ", "")
    return (bb(intro) + "\n\n[spoiler=Настройки палитры: переменная и что она меняет]\n"
            + items + "\n[/spoiler]\n\n" + bb(tips))


def club(ver, imports, styles, guide, topic):
    """Общий гайд для обоих клубов, у каждого свой топик обратной связи."""
    repo = "https://github.com/Hikisey/shikimori-theme"
    raw = f"https://raw.githubusercontent.com/Hikisey/shikimori-theme/{ver}"
    # Снимки пересняты после выпуска v2.4.7. Следующий тег уже будет содержать их.
    images = raw.replace('/v2.4.7', '/15d549aba0f5d3101af7a8d13b9c7011861be19e') if ver == 'v2.4.7' else raw
    out = [f"""[center][size=18][b]shiki glass[/b][/size]
Тёмная стеклянная тема для shikimori.io и shikimori.rip
Компьютер и телефон · [url={repo}/releases/tag/{ver}]Что нового в {ver}[/url][/center]

[size=15][b]Обновить до {ver}[/b][/size]

Уже пользуетесь shiki glass? Для всех шести оформлений подходит один блок. Промежуточные версии можно пропустить.

1. Скопируйте все четыре строки ниже.
2. Откройте [b]Настройки → Внешний вид сайта → Стили сайта[/b].
3. Замените [b]только четыре строки @import[/b] от part_01.css до part_04.css. Всё ниже оставьте как есть — сохранятся цвета, обои, баннер и личные стили.
4. Нажмите [b]Сохранить[/b] и обновите страницу.

```css
{imports}
```
Версию смотрите в строках @import или внизу страницы на компьютере. Номера в комментариях и ссылках на обои менять не нужно.

Если на GitHub уже вышла новая версия, скопируйте [url={repo}#обновление]актуальный блок обновления[/url].

[hr]
[size=15][b]Установить впервые или сменить оформление[/b][/size]

Выберите оформление в разделе «Готовые темы». Раскройте «CSS-код темы», скопируйте код [b]целиком[/b] и вставьте в пустое поле «Стили сайта». Нажмите [b]Сохранить[/b] и обновите страницу. Четыре строки из блока обновления уже внутри.

Если у вас есть свои стили, сначала сохраните их копию. Чтобы добавить shiki glass со стандартным оформлением к своему CSS, вставьте четыре строки из блока обновления в самый верх поля. На shikimori.io дополнительные импорты после них могут не загрузиться.

[hr]
[size=15][b]Всплывающие карточки при наведении[/b][/size]

Чтобы при наведении на постер появлялось окно с описанием аниме, добавьте эти две строки [b]в самый конец[/b] поля «Стили сайта» и сохраните. Чтобы выключить карточки, удалите обе строки.
```css
.tooltip {{ visibility: visible !important; opacity: 1 !important; pointer-events: auto !important; }}
.tooltip * {{ visibility: inherit !important; pointer-events: auto !important; }}
```

[hr]
[size=15][b]Цвета, обои и баннер[/b][/size]

{guide}

[spoiler=Если установлены только четыре строки: пример настройки]
Добавьте этот блок под четырьмя строками @import. Замените адреса в кавычках на свои или удалите строки с ненужными картинками.
```css
@media screen and (min-width: 1px) {{
  html:root {{
    --accent: 150, 184, 236;
    --bg-image: url("https://…/обои.webp");
    --bg-image-mobile: url("https://…/обои-телефон.webp");
    --profile-banner: url("https://…/баннер.webp");
  }}
}}
```
[/spoiler]

[hr]
[size=15][b]Готовые темы[/b][/size]
"""]
    for slug, (name, _) in THEMES.items():
        title = name + (" (по умолчанию)" if slug == DEFAULT else "")
        out.append(f"""[b]{title}[/b] — {DESC[slug][0]}
[img]{images}/themes/{slug}/preview.webp[/img]
[spoiler=CSS-код темы «{name}» — скопируйте целиком]
```css
{styles[slug]}
```
Тот же файл: [url={raw}/themes/{slug}/site.css]raw[/url] · [url={repo}/blob/{ver}/themes/{slug}/site.css]GitHub[/url][/spoiler]
""")
    out.append(f"""[hr]
[size=15][b]Помощь[/b][/size]

Если строк @import у темы больше или меньше четырёх, сохраните копию стиля и замените все импорты shiki glass блоком выше. Отдельная строка с CodeMirror_dark.css не нужна: редактор встроен.

Если какая-то часть не загрузилась, откройте сброс кеша на своём сайте: [url=https://shikimori.io/tests/reset_styles_cache]shikimori.io[/url] · [url=https://shikimori.rip/tests/reset_styles_cache]shikimori.rip[/url]. Вставьте адрес этой части из строк @import, отправьте форму, сохраните стиль ещё раз и обновите страницу.

[url={repo}]Инструкция на GitHub[/url] · [url={repo}/releases]История обновлений[/url] · [url={topic}]Баги и предложения[/url]

Основа темы: [url=https://github.com/ed-main]E-design от ed-main[/url].
""")
    return "\n".join(out)


if __name__ == "__main__":
    main()
