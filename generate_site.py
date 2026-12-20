#!/usr/bin/env python3
"""Static generator for the official FluxShell website (RU/EN, responsive, no external dependencies)."""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parent
SITE = "https://fluxshell.github.io/"
ORG = "https://github.com/FluxShell"
APP = ORG + "/fluxshell-app"
RELEASES = ORG + "/fluxshell-releases"
ISSUES = APP + "/issues"
REPO_BASE = "https://fluxshell.github.io/fluxshell-repository/"

REL = {
    "android": {
        "version": "0.1.0-alpha.4.5.7", "code": 32,
        "tag": "v0.1.0-alpha.4.5.7",
        "apk": "https://github.com/FluxShell/fluxshell-releases/releases/download/v0.1.0-alpha.4.5.7/FluxShell-0.1.0-alpha.4.5.7-arm64.apk",
        "sums": "https://github.com/FluxShell/fluxshell-releases/releases/download/v0.1.0-alpha.4.5.7/SHA256SUMS.txt",
        "page": "https://github.com/FluxShell/fluxshell-releases/releases/tag/v0.1.0-alpha.4.5.7",
        "sha": "0d8534d6c565dba89d672dfe94b8c14480c69afb31f6d7f472cb2120e1c45880",
        "size": "41.5 MiB",
        "cert": "ac3a688b867bce138ab9c43140e28a850919b8d44eca7bf1106920581e8b555f",
    },
    "desktop": {
        "version": "0.1.0-alpha.8.8", "prev": "0.1.0-alpha.8.8",
        "tag": "desktop-v0.1.0-alpha.8.8", "prev_tag": "desktop-v0.1.0-alpha.8.8",
        "setup": "https://github.com/FluxShell/fluxshell-releases/releases/download/desktop-v0.1.0-alpha.8.8/FluxShell-0.1.0-alpha.8.8-Setup-x64.exe",
        "sums": "https://github.com/FluxShell/fluxshell-releases/releases/download/desktop-v0.1.0-alpha.8.8/SHA256SUMS.txt",
        "page": "https://github.com/FluxShell/fluxshell-releases/releases/tag/desktop-v0.1.0-alpha.8.8",
        "sha": "4068b74b2f651cff30d11fca62e8371809cc5877e63ef4fe393323d5ff31e6f4",
        "size": "45.7 MiB",
        "prev_setup": "https://github.com/FluxShell/fluxshell-releases/releases/download/desktop-v0.1.0-alpha.8.8/FluxShell-0.1.0-alpha.8.8-Setup-x64.exe",
        "prev_page": "https://github.com/FluxShell/fluxshell-releases/releases/tag/desktop-v0.1.0-alpha.8.8",
        "prev_sha": "b320aa4bf8b11ab5ae2e0306376aee4542509aa1b4849e5be0f5e93bad91000f",
    },
    "relay": {
        "version": "1.0.1", "tag": "relay-v1.0.1",
        "archive": "https://github.com/FluxShell/fluxshell-releases/releases/download/relay-v1.0.1/FluxShell-Relay-1.0.1-src.tar.gz",
        "sums": "https://github.com/FluxShell/fluxshell-releases/releases/download/relay-v1.0.1/SHA256SUMS.txt",
        "page": "https://github.com/FluxShell/fluxshell-releases/releases/tag/relay-v1.0.1",
        "sha": "d48f0d85b9a0a98d509ee5f440b3f88f4a514669828c60b5d1f8a310b2e62b6f",
    },
}

M = {
    True: {
        "lang": "ru", "code": "ru", "suffix": "", "other": "en.html", "other_label": "EN", "other_lang": "en",
        "brand": "FluxShell", "alpha": "Alpha · предварительная версия",
        "nav": [("index.html", "Главная"), ("android.html", "Android"), ("desktop.html", "Desktop"), ("relay.html", "Relay"), ("download.html", "Скачать"), ("docs.html", "Установка"), ("changelog.html", "Обновления"), ("faq.html", "FAQ"), ("security.html", "Безопасность")],
        "footer_title": "FluxShell — терминал, SSH/SFTP и удалённое управление для Android и Windows.",
        "footer_links": "GitHub · Issues · Документация · Релизы · APT-репозиторий · Каталог пакетов · Конфиденциальность",
        "site": "Официальный сайт", "download": "Скачать", "release_notes": "Заметки релиза", "checksums": "Контрольные суммы",
        "known": "Известные ограничения",
        "labels": {
            "experimental": "Экспериментально", "verified": "Проверено", "not_verified": "Не проверено на устройстве",
            "alpha": "Alpha", "stable": "Стабильный", "prerelease": "Предварительный",
        },
    },
    False: {
        "lang": "en", "code": "en", "suffix": "-en", "other": "index.html", "other_label": "RU", "other_lang": "ru",
        "brand": "FluxShell", "alpha": "Alpha · pre-release",
        "nav": [("en.html", "Home"), ("android-en.html", "Android"), ("desktop-en.html", "Desktop"), ("relay-en.html", "Relay"), ("download-en.html", "Download"), ("docs-en.html", "Install & setup"), ("changelog-en.html", "Changelog"), ("faq-en.html", "FAQ"), ("security-en.html", "Security")],
        "footer_title": "FluxShell — terminal, SSH/SFTP and remote control for Android and Windows.",
        "footer_links": "GitHub · Issues · Docs · Releases · APT repository · Package catalog · Privacy",
        "site": "Official website", "download": "Download", "release_notes": "Release notes", "checksums": "Checksums",
        "known": "Known limitations",
        "labels": {
            "experimental": "Experimental", "verified": "Verified", "not_verified": "Not verified on device",
            "alpha": "Alpha", "stable": "Stable", "prerelease": "Prerelease",
        },
    },
}

# Page content in RU and EN. Each entry: title, subtitle, body HTML built below.
def e(s): return html.escape(str(s))

def page_url(fname): return SITE + fname

def badge(text, kind="alpha"): return f'<span class="badge badge-{kind}">{e(text)}</span>'

def link_btn(url, text, primary=False, small=False):
    cls = "btn " + ("btn-primary" if primary else "btn-secondary") + (" btn-sm" if small else "")
    return f'<a class="{cls}" href="{e(url)}">{e(text)}</a>'

def card(title, body, icon="", badge_html=""):
    ic = f'<div class="card-icon">{icon}</div>' if icon else ''
    bd = f'<div class="card-badge">{badge_html}</div>' if badge_html else ''
    return f'<article class="card">{ic}{bd}<h3>{title}</h3><p>{body}</p></article>'

def update_cards(lang, include_all=True):
    ru = lang is True
    a, d, r = REL["android"], REL["desktop"], REL["relay"]
    txt = {
        "android_title": "FluxShell для Android", "desktop_title": "FluxShell Desktop для Windows", "relay_title": "FluxShell Relay (self-hosted)",
        "android_desc": "Терминал, SSH/SFTP, tmux, Flux AI и клиент FluxShell Remote.", "desktop_desc": "Терминал ConPTY, SSH/SFTP, Flux AI, Sync 2.0, Remote-хост и клиент, проверка обновлений.",
        "relay_desc": "Собственный сервер для Sync 2.0 и Remote: аккаунты, TOTP MFA, непрозрачная очередь E2EE-конвертов.",
    } if ru else {
        "android_title": "FluxShell for Android", "desktop_title": "FluxShell Desktop for Windows", "relay_title": "FluxShell Relay (self-hosted)",
        "android_desc": "Terminal, SSH/SFTP, tmux, Flux AI and FluxShell Remote client.", "desktop_desc": "ConPTY terminal, SSH/SFTP, Flux AI, Sync 2.0, Remote host and client, update checks.",
        "relay_desc": "Self-hosted server for Sync 2.0 and Remote: accounts, TOTP MFA, opaque E2EE envelope queue.",
    }
    cards = [
        f'''<article class="download-card"><div class="dc-head"><h3>{txt["android_title"]}</h3>{badge("Alpha")}</div>
<p class="meta">0.1.0-alpha.4.5.7 · versionCode 32 · ARM64 · Signed APK</p><p>{txt["android_desc"]}</p>
<div class="btn-row">{link_btn(a["apk"], ("Скачать APK" if ru else "Download APK"), True)}{link_btn(a["page"], M[ru]["release_notes"], small=True)}{link_btn(a["sums"], "SHA256SUMS", small=True)}</div>
<p class="hash">SHA-256: <code>{a["sha"]}</code></p>
<p class="note">{("Сертификат существующего ключа FluxShell: " if ru else "Existing FluxShell signing certificate: ")}<code>{a["cert"]}</code></p></article>''',
        f'''<article class="download-card"><div class="dc-head"><h3>{txt["desktop_title"]}</h3>{badge("Alpha")}</div>
<p class="meta">0.1.0-alpha.8.8 · Windows 10/11 x64 · self-contained Setup.exe</p><p>{txt["desktop_desc"]}</p>
<div class="btn-row">{link_btn(d["setup"], ("Скачать Setup.exe" if ru else "Download Setup.exe"), True)}{link_btn(d["page"], M[ru]["release_notes"], small=True)}{link_btn(d["sums"], "SHA256SUMS", small=True)}</div>
<p class="hash">SHA-256: <code>{d["sha"]}</code></p>
<p class="note">{("Предыдущая версия 8.3: " if ru else "Previous 8.3 release: ")}<a href="{d["prev_page"]}">desktop-v0.1.0-alpha.8.3</a> · <a href="{d["prev_setup"]}">Setup.exe</a></p></article>''',
        f'''<article class="download-card"><div class="dc-head"><h3>{txt["relay_title"]}</h3>{badge("Alpha")}</div>
<p class="meta">1.0.1 · Node.js 24 / Docker Compose + Caddy · GPL-3.0-only</p><p>{txt["relay_desc"]}</p>
<div class="btn-row">{link_btn(r["archive"], ("Скачать архив исходников" if ru else "Download source archive"), True)}{link_btn(r["page"], M[ru]["release_notes"], small=True)}{link_btn(r["sums"], "SHA256SUMS", small=True)}</div>
<p class="hash">SHA-256: <code>{r["sha"]}</code></p></article>''',
    ]
    return "\n".join(cards)

MOBILE_NAV = '''<input type="checkbox" id="nav-toggle" class="nav-toggle" aria-label="Menu">
<label for="nav-toggle" class="nav-burger" aria-hidden="true">☰</label>'''

def render(lang, fname, title, description, body, active=None):
    t = M[lang]; ru = lang is True
    other = t["other"]
    # language switch target mapping
    base = fname[:-5] if fname.endswith(".html") else fname
    if ru:
        pairs = {"index.html": "en.html"}
        other_file = pairs.get(fname, base + "-en.html" if fname != "en.html" else "index.html")
    else:
        other_file = "index.html" if fname == "en.html" else base.replace("-en", "") + ".html"
    if fname in ("privacy.html", "packages.html"): other_file = fname.replace(".html", "-en.html")
    if fname in ("privacy-en.html", "packages-en.html"): other_file = fname.replace("-en.html", ".html")
    nav_items = []
    for href, label in t["nav"]:
        cls = ' class="active"' if active == label else ''
        nav_items.append(f'<a href="{href}"{cls}>{e(label)}</a>')
    canonical = page_url(fname)
    hreflang_self = "ru" if ru else "en"; hreflang_other = "en" if ru else "ru"
    html_doc = f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} — FluxShell</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="{hreflang_self}" href="{canonical}">
<link rel="alternate" hreflang="{hreflang_other}" href="{page_url(other_file)}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="site.css">
<meta property="og:title" content="{e(title)} — FluxShell">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
</head>
<body>
<header class="site-header"><div class="wrap nav-wrap">
<a class="brand" href="{t["nav"][0][0]}"><span class="logo">&gt;_</span> FluxShell</a>
{MOBILE_NAV}
<nav class="main-nav" aria-label="Main navigation">
{''.join(nav_items)}
<a class="lang-switch" href="{other_file}" lang="{t["other_lang"]}">{t["other_label"]}</a>
</nav>
</div></header>
<main>
{body}
</main>
<footer class="site-footer"><div class="wrap footer-grid">
<div><a class="brand" href="{t["nav"][0][0]}"><span class="logo">&gt;_</span> FluxShell</a><p>{e(t["footer_title"])}</p><p class="note">{e(t["alpha"])}</p></div>
<div class="footer-links">
<a href="{ORG}">GitHub</a><a href="{ISSUES}">Issues</a><a href="docs{t["suffix"]}.html">{("Документация" if ru else "Docs")}</a><a href="{RELEASES}/releases">{("Релизы" if ru else "Releases")}</a><a href="{ORG}/fluxshell-repository">{("APT-репозиторий" if ru else "APT repository")}</a><a href="packages{t["suffix"]}.html">{("Каталог пакетов" if ru else "Package catalog")}</a><a href="privacy{t["suffix"]}.html">{("Конфиденциальность" if ru else "Privacy")}</a>
</div></div></footer>
</body></html>
'''
    return html_doc

def hero(eyebrow, h1, lead, actions="", badges_html=""):
    return f'''<section class="hero"><div class="wrap">
<p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="lead">{lead}</p>
{f'<div class="badges">{badges_html}</div>' if badges_html else ''}
{f'<div class="btn-row">{actions}</div>' if actions else ''}
</div></section>'''

def section(inner, cls=""):
    return f'<section class="section {cls}"><div class="wrap">{inner}</div></section>'

def build_pages():
    pages = {}
    for ru in (True, False):
        t = M[ru]; sfx = t["suffix"]
        # ---------- HOME ----------
        if ru:
            title = "Терминал, SSH/SFTP, Sync 2.0 и Remote для Android и Windows"
            desc = "FluxShell — бесплатный терминал, SSH/SFTP-клиент, рабочее пространство и удалённое управление для Android и Windows. Alpha-сборки, E2EE Sync 2.0, self-hosted Relay."
            hero_html = hero("ОФИЦИАЛЬНЫЙ ПРОЕКТ FLUXSHELL",
                'Терминал. <em>SSH.</em><br>Удалённое управление.',
                "FluxShell объединяет терминал, SSH/SFTP, tmux, ProxyJump, Flux AI, Sync 2.0 с E2EE и FluxShell Remote в приложениях для Android и Windows. Все текущие сборки — предварительные Alpha.",
                link_btn(f'v0.1.0-alpha.4.5.7', "Скачать Android APK", True).replace('href="v0.1.0-alpha.4.5.7"', f'href="{REL["android"]["apk"]}"')
                + link_btn(REL["desktop"]["setup"], "Скачать Windows Setup.exe", True)
                + link_btn("download.html", "Все версии и контрольные суммы")
                + link_btn(ORG, "GitHub"),
                badge("Alpha · 0.1.0-alpha.4.5.7 / 0.1.0-alpha.8.8", "alpha") + badge("GPL-3.0-only", "neutral") + badge("F-Droid compatible", "ok"))
            components = f'''<div class="grid grid-3">
<article class="component-card"><div class="cc-top"><h3>FluxShell Android</h3>{badge("Alpha")}</div><p class="meta">0.1.0-alpha.4.5.7 · versionCode 32 · ARM64</p><p>Терминал на базе Termux, SSH/SFTP, tmux, ProxyJump, Flux AI в SSH-сессии, Sync 2.0 E2EE, клиент Remote, встроенное руководство (28 статей RU/EN).</p><div class="btn-row">{link_btn("android.html", "Подробнее", True, True)}{link_btn(REL["android"]["apk"], "APK", small=True)}</div></article>
<article class="component-card"><div class="cc-top"><h3>FluxShell Desktop</h3>{badge("Alpha")}</div><p class="meta">0.1.0-alpha.8.8 · Windows 10/11 x64</p><p>WPF/.NET 10: ConPTY-терминал (PowerShell/CMD/WSL), SSH/SFTP, Flux AI (Codex, OpenCode, OpenAI-совместимый API), Remote-хост и клиент, безопасная проверка обновлений.</p><div class="btn-row">{link_btn("desktop.html", "Подробнее", True, True)}{link_btn(REL["desktop"]["setup"], "Setup.exe", small=True)}</div></article>
<article class="component-card"><div class="cc-top"><h3>FluxShell Relay</h3>{badge("Alpha")}</div><p class="meta">1.0.1 · self-hosted · исходники</p><p>Собственный сервер для Sync 2.0 и Remote: аккаунты scrypt, TOTP MFA, закрытая регистрация, лимиты, WebSocket-канал устройств, непрозрачная очередь E2EE-конвертов, админ-панель.</p><div class="btn-row">{link_btn("relay.html", "Подробнее", True, True)}{link_btn(REL["relay"]["archive"], "Архив", small=True)}</div></article>
</div>'''
            features = f'''<p class="eyebrow">ВОЗМОЖНОСТИ</p><h2>Один инструмент для работы с серверами и компьютером</h2>
<div class="grid grid-3">
{card("SSH-центр", "Профили, группы, избранное, авторизация по ключу, паролю и SSH Agent, проверка ключа сервера, история подключений.", "&gt;_")}
{card("SFTP и файлы", "Двухпанельный файловый менеджер, загрузка и скачивание с прогрессом, отмена и повтор, редактор с поиском/заменой и историей.", "⇅")}
{card("tmux и ProxyJump", "Постоянные tmux-сессии с автоматическим переподключением и продолжением работы; подключение через jump-хосты.", "⌘")}
{card("Flux AI", "Codex (Windows локально/по SSH; Android внутри SSH-сессии), OpenCode (Windows ACP), OpenAI-совместимый API (Windows). Пользователь подключает свой аккаунт или API-ключ.", "✦")}
{card("Sync 2.0 · E2EE", "Двусторонняя синхронизация профилей, групп, ProxyJump, tmux, настроек и — по отдельному согласию — паролей SSH. ECDSA P-256, ECDH + HKDF-SHA256, AES-256-GCM; приватные ключи и AI-ключи не передаются.", "⇄")}
{card("FluxShell Remote", "Управление Windows-ПК с Android или другого ПК: рабочий стол, мышь/клавиатура, жесты, мониторы, буфер обмена, терминал, файлы, мониторинг, процессы, питание. Каждый сеанс требует подтверждения на ПК.", "▣")}
{card("LAN · Cloud · Self-hosted · AUTO", "Прямое подключение в локальной сети (Sync/привязка — TLS 47823, Remote — 47824), официальный Cloud (если настроен), собственный Relay с произвольным HTTPS-адресом и портом, режим AUTO с LAN в приоритете.", "◎")}
{card("Безопасность", "DPAPI (Windows) и Android Keystore для ключей устройства, SAS-подтверждение привязки, обязательное подтверждение Remote-сеанса, Relay не видит открытый текст, HTTPS и проверка сертификатов.", "⛨")}
{card("Встроенное руководство", "28 статей на русском и английском, поиск, категории, 6 пошаговых мастеров настройки. Работает без интернета.", "?")}
</div>'''
            updates = f'''<p class="eyebrow">ОБНОВЛЕНИЯ</p><h2>Безопасные обновления и раздельные каналы</h2>
<div class="grid grid-2">
{card("Android · FluxUpdater", "Приложение читает HTTPS-манифест <code>app-update.json</code> (schema 1, обратная совместимость), проверяет размер, SHA-256, версию и сертификат подписи APK и предлагает установку только после подтверждения. Каналы Alpha и Stable разделены; в F-Droid-сборке self-update отключён.", "↻")}
{card("Windows · FluxShell Desktop 0.1.0-alpha.8.8+", "«Настройки → Обновления»: выбор канала Alpha/Stable, проверка по HTTPS с официального адреса без редиректов, строгая проверка манифеста и SHA-256 загружаемого установщика, уведомление при запуске. Автоматической установки нет — только по согласию пользователя.", "↻")}
</div>'''
            shots = f'''<p class="eyebrow">ИНТЕРФЕЙС</p><h2>Реальные экраны FluxShell Desktop</h2>
<p class="lead-sm">Скриншоты получены на изолированном тестовом профиле без персональных данных. QR-код и коды привязки на экране «Устройства» относятся к временному тестовому ключу.</p>
<div class="shots">
<figure><img src="screenshots/desktop-sync-server-ru-1320x820.png" alt="FluxShell Desktop — Sync 2.0 и сервер подключения" loading="lazy"><figcaption>Sync 2.0 · E2EE и сервер подключения</figcaption></figure>
<figure><img src="screenshots/desktop-remote-ru-1320x820.png" alt="FluxShell Desktop — FluxShell Remote" loading="lazy"><figcaption>FluxShell Remote: разрешения и диагностика</figcaption></figure>
<figure><img src="screenshots/desktop-devices-pairing-ru-1320x820.png" alt="FluxShell Desktop — привязка устройства" loading="lazy"><figcaption>Устройства: привязка и встроенная справка</figcaption></figure>
<figure><img src="screenshots/desktop-help-guide-ru-1320x820.png" alt="FluxShell Desktop — руководство" loading="lazy"><figcaption>Встроенное руководство «Помощь»</figcaption></figure>
</div>
<p class="note">Скриншоты Android-интерфейса на физическом устройстве пока не сняты; приложение проверено сборкой и автономными тестами.</p>'''
            limits = f'''<div class="notice notice-warn"><h3>{e(t["known"])}</h3><ul>
<li>Все сборки — <strong>Alpha</strong>; возможны ошибки и несовместимости. Перед установкой сделайте резервную копию.</li>
<li><strong>Реальные проверки на физическом Android (iQOO I2405, Android 15, QA-сборка 4.5.5 (Sync/Remote) / 4.5.7 (UI 2.1)):</strong> Sync 2.0 Android↔Windows через публичный Relay (доверие по отпечатку, двустороннее применение профилей) и FluxShell Remote Android→Windows через Relay (подтверждение сеанса, экран, терминал, мониторинг, отключение) — PASS. Не проверялись Windows→Windows Remote, live MFA/приглашения/лимиты и восстановление бэкапа Relay.</li>
<li>На физическом устройстве проверены Sync 2.0 и Remote через Relay в QA-сборке 4.5.5; Windows→Windows Remote и часть разделов Android UI не проверялись.</li>
<li>Docker Compose/Caddy/HTTPS для Relay не запускались в среде разработки; проверены Node-тесты на loopback и публичный HTTPS/WSS на уровне протокола.</li>
<li>Канал Stable пока не содержит релизов. Установщик Windows не имеет Authenticode-подписи — проверяйте SHA-256. Независимый аудит безопасности не проводился.</li>
</ul></div>'''
            body = hero_html + section(components, "section-alt") + section(features) + section(updates, "section-alt") + section(shots) + section(limits)
        else:
            title = "Terminal, SSH/SFTP, Sync 2.0 and Remote for Android and Windows"
            desc = "FluxShell is a free terminal, SSH/SFTP client, workspace and remote control tool for Android and Windows. Alpha builds, E2EE Sync 2.0, self-hosted Relay."
            hero_html = hero("OFFICIAL FLUXSHELL PROJECT",
                'Terminal. <em>SSH.</em><br>Remote control.',
                "FluxShell combines a terminal, SSH/SFTP, tmux, ProxyJump, Flux AI, E2EE Sync 2.0 and FluxShell Remote in apps for Android and Windows. All current builds are pre-release Alpha.",
                link_btn(REL["android"]["apk"], "Download Android APK", True) + link_btn(REL["desktop"]["setup"], "Download Windows Setup.exe", True) + link_btn("download-en.html", "All versions & checksums") + link_btn(ORG, "GitHub"),
                badge("Alpha · 0.1.0-alpha.4.5.7 / 0.1.0-alpha.8.8", "alpha") + badge("GPL-3.0-only", "neutral") + badge("F-Droid compatible", "ok"))
            components = f'''<div class="grid grid-3">
<article class="component-card"><div class="cc-top"><h3>FluxShell Android</h3>{badge("Alpha")}</div><p class="meta">0.1.0-alpha.4.5.7 · versionCode 32 · ARM64</p><p>Termux-based terminal, SSH/SFTP, tmux, ProxyJump, Flux AI inside the SSH session, E2EE Sync 2.0, Remote client and a built-in guide (28 articles RU/EN).</p><div class="btn-row">{link_btn("android-en.html", "Learn more", True, True)}{link_btn(REL["android"]["apk"], "APK", small=True)}</div></article>
<article class="component-card"><div class="cc-top"><h3>FluxShell Desktop</h3>{badge("Alpha")}</div><p class="meta">0.1.0-alpha.8.8 · Windows 10/11 x64</p><p>WPF/.NET 10: ConPTY terminal (PowerShell/CMD/WSL), SSH/SFTP, Flux AI (Codex, OpenCode, OpenAI-compatible API), Remote host and client, safe update checks.</p><div class="btn-row">{link_btn("desktop-en.html", "Learn more", True, True)}{link_btn(REL["desktop"]["setup"], "Setup.exe", small=True)}</div></article>
<article class="component-card"><div class="cc-top"><h3>FluxShell Relay</h3>{badge("Alpha")}</div><p class="meta">1.0.1 · self-hosted · source archive</p><p>Your own server for Sync 2.0 and Remote: scrypt accounts, TOTP MFA, closed registration, quotas, WebSocket device channel, opaque E2EE envelope queue, admin panel.</p><div class="btn-row">{link_btn("relay-en.html", "Learn more", True, True)}{link_btn(REL["relay"]["archive"], "Archive", small=True)}</div></article>
</div>'''
            features = f'''<p class="eyebrow">FEATURES</p><h2>One toolkit for servers and remote computers</h2>
<div class="grid grid-3">
{card("SSH hub", "Profiles, groups, favorites, key/password/SSH Agent auth, host-key verification and connection history.", "&gt;_")}
{card("SFTP & files", "Dual-pane file manager, upload/download with progress, cancel and retry, editor with search/replace and history.", "⇅")}
{card("tmux & ProxyJump", "Persistent tmux sessions with automatic reconnect and work resumption; jump-host connections.", "⌘")}
{card("Flux AI", "Codex (Windows local/SSH; Android inside the SSH session), OpenCode (Windows ACP), OpenAI-compatible API (Windows). You connect your own account or API key.", "✦")}
{card("Sync 2.0 · E2EE", "Two-way sync of profiles, groups, ProxyJump, tmux, settings and — with separate consent — SSH passwords. ECDSA P-256, ECDH + HKDF-SHA256, AES-256-GCM; private SSH keys and AI keys are never synced.", "⇄")}
{card("FluxShell Remote", "Control a Windows PC from Android or another PC: desktop, mouse/keyboard, gestures, monitors, clipboard, terminal, files, monitoring, processes, power. Every session requires confirmation on the PC.", "▣")}
{card("LAN · Cloud · Self-hosted · AUTO", "Direct LAN connection (sync/pairing TLS 47823, Remote 47824), official Cloud (when configured), your own Relay with any HTTPS URL and port, AUTO mode with LAN first.", "◎")}
{card("Security", "DPAPI (Windows) and Android Keystore for device keys, SAS pairing confirmation, mandatory Remote session confirmation, opaque Relay payloads, HTTPS with certificate validation.", "⛨")}
{card("Built-in guide", "28 offline articles in Russian and English, search, categories and 6 step-by-step setup wizards.", "?")}
</div>'''
            updates = f'''<p class="eyebrow">UPDATES</p><h2>Safe updates and separate channels</h2>
<div class="grid grid-2">
{card("Android · FluxUpdater", "The app reads the HTTPS manifest <code>app-update.json</code> (schema 1, backward compatible), verifies size, SHA-256, version and APK signing certificate, and installs only after user confirmation. Alpha and Stable channels are separated; F-Droid builds disable self-update.", "↻")}
{card("Windows · FluxShell Desktop 0.1.0-alpha.8.8+", "Settings → Updates: Alpha/Stable channel selection, HTTPS-only manifest check from the official origin without redirects, strict manifest and SHA-256 verification of the downloaded installer, startup notification. Nothing installs automatically — user action only.", "↻")}
</div>'''
            shots = f'''<p class="eyebrow">INTERFACE</p><h2>Real FluxShell Desktop screens</h2>
<p class="lead-sm">Captured on an isolated test profile with no personal data. The QR code and pairing codes on the Devices screen belong to a temporary test key.</p>
<div class="shots">
<figure><img src="screenshots/desktop-sync-server-ru-1320x820.png" alt="FluxShell Desktop — Sync 2.0 and server connection" loading="lazy"><figcaption>Sync 2.0 · E2EE and server connection</figcaption></figure>
<figure><img src="screenshots/desktop-remote-ru-1320x820.png" alt="FluxShell Desktop — FluxShell Remote" loading="lazy"><figcaption>FluxShell Remote: permissions and diagnostics</figcaption></figure>
<figure><img src="screenshots/desktop-devices-pairing-ru-1320x820.png" alt="FluxShell Desktop — device pairing" loading="lazy"><figcaption>Devices: pairing and built-in help</figcaption></figure>
<figure><img src="screenshots/desktop-help-guide-ru-1320x820.png" alt="FluxShell Desktop — guide" loading="lazy"><figcaption>Built-in “Help” guide</figcaption></figure>
</div>
<p class="note">Android UI screenshots from a physical device are not available yet; the app is verified by build and standalone tests.</p>'''
            limits = f'''<div class="notice notice-warn"><h3>{e(t["known"])}</h3><ul>
<li>All builds are <strong>Alpha</strong>; bugs and incompatibilities are possible. Back up important data first.</li>
<li><strong>Real physical-device checks (iQOO I2405, Android 15, QA builds 4.5.5 (Sync/Remote) / 4.5.7 (UI 2.1)):</strong> Sync 2.0 Android↔Windows via public Relay (fingerprint trust, bidirectional profile apply) and FluxShell Remote Android→Windows via Relay (session confirmation, screen, terminal, monitoring, disconnect) — PASS. Windows→Windows Remote, live MFA/invites/quota limits and Relay backup restore were not tested.</li>
<li>On a physical device Sync 2.0 and Remote over Relay were tested in QA builds 4.5.5 (Sync/Remote) / 4.5.7 (UI 2.1); Windows→Windows Remote and parts of Android UI were not tested.</li>
<li>Relay Docker Compose/Caddy/HTTPS was not run in the development environment; Node loopback tests and protocol-level public HTTPS/WSS were verified.</li>
<li>The Stable channel has no release yet. The Windows installer has no Authenticode signature — verify SHA-256. No independent security audit yet.</li>
</ul></div>'''
            body = hero_html + section(components, "section-alt") + section(features) + section(updates, "section-alt") + section(shots) + section(limits)
        pages[f"index.html" if ru else "en.html"] = render(ru, "index.html" if ru else "en.html", title, desc, body, active="Главная" if ru else "Home")

        # ---------- ANDROID ----------
        if ru:
            body = hero("FLUXSHELL ANDROID", 'FluxShell для <em>Android</em>',
                "Терминал на базе Termux, SSH/SFTP, tmux, ProxyJump, Flux AI в SSH-сессии, Sync 2.0 E2EE, клиент FluxShell Remote и встроенное руководство.",
                link_btn(REL["android"]["apk"], "Скачать APK 0.1.0-alpha.4.5.7", True) + link_btn(REL["android"]["page"], "Релиз на GitHub") + link_btn(REL["android"]["sums"], "SHA256SUMS"),
                badge("Alpha · versionCode 30", "alpha") + badge("ARM64 · Signed APK", "ok") + badge("F-Droid compatible", "ok"))
            body += section(f'''<div class="grid grid-2">
{card("Терминал и рабочее пространство", "Локальный терминал (Termux-оболочка), вкладки, поиск, настройка шрифта, кнопки специальных клавиш, встроенная справка.", "&gt;_")}
{card("SSH, SFTP, tmux, ProxyJump", "Профили и группы, ключи/пароли/SSH Agent, проверка ключа сервера, постоянные tmux-сессии, jump-хосты, файловый менеджер SFTP.", "⇄")}
{card("Flux AI в SSH-сессии", "Codex запускается в рабочем пространстве SSH-сервера. Встроенных панелей OpenCode и OpenAI-совместимого API на Android нет — CLI можно запускать в терминале/tmux.", "✦", badge("Ограничение", "neutral"))}
{card("FluxShell Remote", "Клиент удалённого управления Windows-ПК: рабочий стол по E2EE, тачпад-жесты, масштаб, мониторы, качество/FPS, только просмотр, буфер обмена, терминал, файлы, мониторинг, процессы, питание.", "▣")}
{card("Sync 2.0 · E2EE", "Двусторонняя синхронизация профилей, настроек и (по согласию) паролей SSH; LAN, Cloud, Self-hosted и AUTO; вход в Self-hosted Relay по HTTPS с любым портом.", "⇄")}
{card("Диагностика Remote без секретов", "Локальный журнал: порты, транспорт, операции, решения и коды ошибок. Без паролей, ключей, содержимого экрана, файлов и буфера обмена.", "⛨")}
</div>''')
            body += section(f'''<p class="eyebrow">УСТАНОВКА</p><h2>Установка и проверка APK</h2>
<div class="grid grid-2"><div class="panel"><h3>1. Скачайте подписанный APK</h3><p>Файл <code>FluxShell-0.1.0-alpha.4.5.7-arm64.apk</code> (ARM64, <code>com.fluxshell</code>, versionCode 32, 41.5 MiB) — только из официального релиза.</p><div class="btn-row">{link_btn(REL["android"]["apk"], "Скачать APK", True, True)}{link_btn(REL["android"]["page"], "Страница релиза", small=True)}</div></div>
<div class="panel"><h3>2. Проверьте SHA-256</h3><p>Сверьте контрольную сумму с <code>SHA256SUMS.txt</code> и страницей релиза. Подпись — существующий сертификат FluxShell (<code>CN=FluxShell, O=FluxShell</code>), схемы v1/v2/v3.</p><p class="hash"><code>{REL["android"]["sha"]}</code></p></div>
<div class="panel"><h3>3. Установите</h3><p>Разрешите установку из выбранного источника и установите APK. Обновление поверх предыдущих версий с тем же сертификатом сохраняет данные (versionCode 32 &gt; 30).</p></div>
<div class="panel"><h3>4. Автообновления и F-Droid</h3><p>Встроенный <code>FluxUpdater</code> читает HTTPS-манифест <code>app-update.json</code> (канал Alpha; Stable пока не выпущен), проверяет SHA-256, версию, пакет и сертификат и предлагает установку только после подтверждения. В F-Droid-сборке (<code>-PfluxshellFdroid=true</code>) self-update отключён. Инструкция F-Droid: <a href="{APP}/blob/main/docs/fdroid/README.md">docs/fdroid/README.md</a>.</p></div></div>''', "section-alt")
            body += section(f'''<div class="notice notice-warn"><h3>Известные ограничения Android</h3><ul>
<li><strong>Реальные проверки на физическом Android (iQOO I2405, Android 15, QA-сборка 4.5.5 (Sync/Remote) / 4.5.7 (UI 2.1)):</strong> Sync 2.0 Android↔Windows через публичный Relay (доверие по отпечатку, двустороннее применение профилей) и FluxShell Remote Android→Windows через Relay (подтверждение сеанса, экран, терминал, мониторинг, отключение) — PASS. Не проверялись Windows→Windows Remote, live MFA/приглашения/лимиты и восстановление бэкапа Relay.</li>
<li>Проверено: сборка и подпись APK 4.5.6 существующим сертификатом, unit-тесты <code>FluxRelayUrlTest</code> (4/4), реальные Sync 2.0 и Remote через Relay на физическом устройстве, публичный HTTPS/WSS.</li>
<li>Android как управляемый хост Remote и unattended-доступ отсутствуют. Независимый аудит безопасности не проводился.</li></ul></div>''')
        else:
            body = hero("FLUXSHELL ANDROID", 'FluxShell for <em>Android</em>',
                "Termux-based terminal, SSH/SFTP, tmux, ProxyJump, Flux AI inside the SSH session, E2EE Sync 2.0, FluxShell Remote client and a built-in guide.",
                link_btn(REL["android"]["apk"], "Download APK 0.1.0-alpha.4.5.7", True) + link_btn(REL["android"]["page"], "GitHub release") + link_btn(REL["android"]["sums"], "SHA256SUMS"),
                badge("Alpha · versionCode 30", "alpha") + badge("ARM64 · Signed APK", "ok") + badge("F-Droid compatible", "ok"))
            body += section(f'''<div class="grid grid-2">
{card("Terminal & workspace", "Local terminal (Termux shell), tabs, search, font settings, extra-key row and built-in offline guide.", "&gt;_")}
{card("SSH, SFTP, tmux, ProxyJump", "Profiles and groups, key/password/SSH Agent auth, host-key verification, persistent tmux sessions, jump hosts, SFTP file manager.", "⇄")}
{card("Flux AI in the SSH session", "Codex runs inside the SSH server workspace. There are no built-in OpenCode or OpenAI-compatible API panels on Android — CLI tools can be run in the terminal/tmux.", "✦", badge("Limitation", "neutral"))}
{card("FluxShell Remote", "Remote control client for a Windows PC: E2EE desktop view, touchpad gestures, zoom, monitors, quality/FPS, view-only, clipboard, terminal, files, monitoring, processes, power.", "▣")}
{card("Sync 2.0 · E2EE", "Two-way sync of profiles, settings and (with consent) SSH passwords; LAN, Cloud, Self-hosted and AUTO; Self-hosted Relay sign-in over HTTPS with a non-standard port.", "⇄")}
{card("No-secrets Remote diagnostics", "Local log with ports, transport, operations, decisions and error codes only — never passwords, keys, screen/file or clipboard content.", "⛨")}
</div>''')
            body += section(f'''<p class="eyebrow">INSTALLATION</p><h2>Install and verify the APK</h2>
<div class="grid grid-2"><div class="panel"><h3>1. Download the signed APK</h3><p><code>FluxShell-0.1.0-alpha.4.5.7-arm64.apk</code> (ARM64, <code>com.fluxshell</code>, versionCode 32, 41.5 MiB) from the official release only.</p><div class="btn-row">{link_btn(REL["android"]["apk"], "Download APK", True, True)}{link_btn(REL["android"]["page"], "Release page", small=True)}</div></div>
<div class="panel"><h3>2. Verify SHA-256</h3><p>Compare the checksum with <code>SHA256SUMS.txt</code> and the release page. Signed with the existing FluxShell certificate (<code>CN=FluxShell, O=FluxShell</code>), v1/v2/v3 schemes.</p><p class="hash"><code>{REL["android"]["sha"]}</code></p></div>
<div class="panel"><h3>3. Install</h3><p>Allow installation from the chosen source and install the APK. Updating over previous versions with the same certificate keeps data (versionCode 32 &gt; 30).</p></div>
<div class="panel"><h3>4. Auto-updates and F-Droid</h3><p>The built-in <code>FluxUpdater</code> reads the HTTPS manifest <code>app-update.json</code> (Alpha channel; Stable has no release yet), verifies SHA-256, version, package and certificate, and offers installation only after user confirmation. F-Droid builds (<code>-PfluxshellFdroid=true</code>) disable self-update. F-Droid notes: <a href="{APP}/blob/main/docs/fdroid/README.md">docs/fdroid/README.md</a>.</p></div></div>''', "section-alt")
            body += section(f'''<div class="notice notice-warn"><h3>Known Android limitations</h3><ul>
<li><strong>Real physical-device checks (iQOO I2405, Android 15, QA builds 4.5.5 (Sync/Remote) / 4.5.7 (UI 2.1)):</strong> Sync 2.0 Android↔Windows via public Relay (fingerprint trust, bidirectional profile apply) and FluxShell Remote Android→Windows via Relay (session confirmation, screen, terminal, monitoring, disconnect) — PASS. Windows→Windows Remote, live MFA/invites/quota limits and Relay backup restore were not tested.</li>
<li>Verified: APK 4.5.6 build and existing signing certificate, <code>FluxRelayUrlTest</code> unit tests (4/4), real Sync 2.0 and Remote over Relay on a physical device, public HTTPS/WSS.</li>
<li>No Android-as-host Remote and no unattended access; no independent security audit yet.</li></ul></div>''')
        pages[f"android{sfx}.html"] = render(ru, f"android{sfx}.html", "FluxShell для Android" if ru else "FluxShell for Android", "Android terminal, SSH/SFTP, Sync 2.0 and Remote client", body, active="Android")

        # ---------- DESKTOP ----------
        shots_html = '''<div class="shots">
<figure><img src="screenshots/desktop-sync-server-ru-1320x820.png" alt="FluxShell Desktop — Sync 2.0" loading="lazy"><figcaption>Sync 2.0 · E2EE</figcaption></figure>
<figure><img src="screenshots/desktop-remote-ru-1320x820.png" alt="FluxShell Desktop — Remote" loading="lazy"><figcaption>FluxShell Remote</figcaption></figure>
<figure><img src="screenshots/desktop-devices-pairing-ru-1320x820.png" alt="FluxShell Desktop — Devices" loading="lazy"><figcaption>Устройства / Devices</figcaption></figure>
<figure><img src="screenshots/desktop-help-guide-ru-1320x820.png" alt="FluxShell Desktop — Help" loading="lazy"><figcaption>Помощь / Help</figcaption></figure>
</div><p class="note">RU interface shown; real screenshots from an isolated test profile, no personal data. Pairing codes/QR belong to a temporary test key.</p>'''
        if ru:
            body = hero("FLUXSHELL DESKTOP", 'FluxShell Desktop для <em>Windows</em>',
                "Нативное WPF-приложение (.NET 10, x64): терминал ConPTY, SSH/SFTP, Flux AI, Sync 2.0 E2EE, FluxShell Remote (хост и клиент), встроенное руководство и безопасная проверка обновлений.",
                link_btn(REL["desktop"]["setup"], "Скачать Setup.exe 0.1.0-alpha.8.8", True) + link_btn(REL["desktop"]["page"], "Релиз на GitHub") + link_btn(REL["desktop"]["sums"], "SHA256SUMS"),
                badge("Alpha · 0.1.0-alpha.8.8", "alpha") + badge("Windows 10/11 x64", "neutral") + badge("Self-contained", "ok"))
            body += section(f'''<div class="grid grid-2">
{card("Терминал ConPTY", "PowerShell, CMD и WSL, вкладки, поиск, настройка шрифта и оболочки по умолчанию, UTF-8.", "&gt;_")}
{card("SSH, SFTP, ProxyJump, tmux", "SSH-центр, ключи и агент, проверка ключа сервера, SFTP с очередью передач, редактор, мониторинг серверов.", "⇄")}
{card("Flux AI", "Codex (локально или по SSH), OpenCode (ACP) и OpenAI-совместимый API. Пользователь указывает собственный ключ; ключ хранится в DPAPI и не синхронизируется.", "✦")}
{card("Sync 2.0 · E2EE и Relay", "Двусторонняя синхронизация, конфликты и история, LAN/Cloud/Self-hosted/AUTO; Self-hosted Relay с нестандартным HTTPS-портом.", "⇄")}
{card("FluxShell Remote", "Хост и клиент: рабочий стол, мышь/клавиатура, терминал, файлы, буфер обмена, мониторинг, процессы, питание; подтверждение каждого сеанса на ПК; диагностика без секретов.", "▣")}
{card("Обновления 0.1.0-alpha.8.8+", "«Настройки → Обновления»: каналы Alpha/Stable, проверка HTTPS-манифеста, уведомление при запуске, скачивание и проверка SHA-256 только по действию пользователя, без автоустановки.", "↻", badge("Новое", "ok"))}
</div>''')
            body += section(f'''<p class="eyebrow">УСТАНОВКА</p><h2>Установка и обновление</h2>
<div class="grid grid-2"><div class="panel"><h3>Требования</h3><p>Windows 10/11 x64. Установщик self-contained — .NET 10 отдельно не требуется. Установка поверх предыдущих версий сохраняет пользовательские данные.</p></div>
<div class="panel"><h3>Проверка перед запуском</h3><p>Установщик Alpha не имеет Authenticode-подписи. Сверьте SHA-256 с <code>SHA256SUMS.txt</code> и страницей релиза.</p><p class="hash"><code>{REL["desktop"]["sha"]}</code></p><div class="btn-row">{link_btn(REL["desktop"]["setup"], "Скачать Setup.exe", True, True)}{link_btn(REL["desktop"]["sums"], "SHA256SUMS", small=True)}</div></div>
<div class="panel"><h3>Автообновление</h3><p>В 0.1.0-alpha.8.8+: «Настройки → Обновления». Манифест загружается только по HTTPS с официального адреса, проверяются поля, официальный URL, размер и SHA-256. Установщик сохраняется в <code>%LOCALAPPDATA%\\FluxShell\\updates</code>; запуск — только по отдельной кнопке. Канал Stable пока пуст.</p></div>
<div class="panel"><h3>Предыдущая версия</h3><p>0.1.0-alpha.8.7 сохранена в релизах.</p><div class="btn-row">{link_btn(REL["desktop"]["prev_page"], "Релиз 8.7", small=True)}{link_btn(REL["desktop"]["prev_setup"], "Setup.exe 8.7", small=True)}</div></div></div>
<h3 class="subhead">Реальные экраны интерфейса</h3>{shots_html}''', "section-alt")
            body += section(f'''<div class="notice notice-warn"><h3>Известные ограничения Desktop</h3><ul>
<li>Alpha-качество; независимый аудит и воспроизводимость установщика не проверялись.</li>
<li>Sync 2.0 и Remote Android→Windows через Relay проверены на физическом устройстве (QA 4.5.5/4.5.7); Windows→Windows Remote не проверялся.</li>
<li>Живая загрузка обновления через UI не проверялась в интерактивном сеансе: проверены разбор манифеста, версии, правила URL/SHA-256 и сборка (178 PASS / 0 FAIL).</li></ul></div>''')
        else:
            body = hero("FLUXSHELL DESKTOP", 'FluxShell Desktop for <em>Windows</em>',
                "Native WPF app (.NET 10, x64): ConPTY terminal, SSH/SFTP, Flux AI, E2EE Sync 2.0, FluxShell Remote (host and client), built-in guide and safe update checks.",
                link_btn(REL["desktop"]["setup"], "Download Setup.exe 0.1.0-alpha.8.8", True) + link_btn(REL["desktop"]["page"], "GitHub release") + link_btn(REL["desktop"]["sums"], "SHA256SUMS"),
                badge("Alpha · 0.1.0-alpha.8.8", "alpha") + badge("Windows 10/11 x64", "neutral") + badge("Self-contained", "ok"))
            body += section(f'''<div class="grid grid-2">
{card("ConPTY terminal", "PowerShell, CMD and WSL, tabs, search, font and default shell settings, UTF-8.", "&gt;_")}
{card("SSH, SFTP, ProxyJump, tmux", "SSH hub, keys and agent, host-key verification, SFTP transfer queue, editor, server monitoring.", "⇄")}
{card("Flux AI", "Codex (local or over SSH), OpenCode (ACP) and OpenAI-compatible API. You provide your own key; it is protected with DPAPI and never synced.", "✦")}
{card("Sync 2.0 · E2EE & Relay", "Two-way sync, conflicts and history, LAN/Cloud/Self-hosted/AUTO; Self-hosted Relay with non-standard HTTPS port.", "⇄")}
{card("FluxShell Remote", "Host and client: desktop, mouse/keyboard, terminal, files, clipboard, monitoring, processes, power; every session requires confirmation on the PC; no-secrets diagnostics.", "▣")}
{card("Updates 0.1.0-alpha.8.8+", "Settings → Updates: Alpha/Stable channels, HTTPS manifest check, startup notification, user-initiated download and SHA-256 verification, no automatic install.", "↻", badge("New", "ok"))}
</div>''')
            body += section(f'''<p class="eyebrow">INSTALLATION</p><h2>Install and update</h2>
<div class="grid grid-2"><div class="panel"><h3>Requirements</h3><p>Windows 10/11 x64. The installer is self-contained — .NET 10 is not required separately. Installing over previous versions keeps user data.</p></div>
<div class="panel"><h3>Verify before running</h3><p>The Alpha installer has no Authenticode signature. Compare SHA-256 with <code>SHA256SUMS.txt</code> and the release page.</p><p class="hash"><code>{REL["desktop"]["sha"]}</code></p><div class="btn-row">{link_btn(REL["desktop"]["setup"], "Download Setup.exe", True, True)}{link_btn(REL["desktop"]["sums"], "SHA256SUMS", small=True)}</div></div>
<div class="panel"><h3>Auto-update</h3><p>In 0.1.0-alpha.8.8+: Settings → Updates. The manifest is fetched only over HTTPS from the official origin; fields, official URL, size and SHA-256 are validated. The installer is stored in <code>%LOCALAPPDATA%\\FluxShell\\updates</code> and launched only by a separate button. The Stable channel is empty for now.</p></div>
<div class="panel"><h3>Previous version</h3><p>0.1.0-alpha.8.6 is preserved in releases.</p><div class="btn-row">{link_btn(REL["desktop"]["prev_page"], "Release 8.7", small=True)}{link_btn(REL["desktop"]["prev_setup"], "Setup.exe 8.7", small=True)}</div></div></div>
<h3 class="subhead">Real interface screens</h3>{shots_html}''', "section-alt")
            body += section(f'''<div class="notice notice-warn"><h3>Known Desktop limitations</h3><ul>
<li>Alpha quality; no independent audit or reproducible installer verification yet.</li>
<li>Sync 2.0 and Remote Android→Windows over Relay were tested on a physical device (QA 4.5.5/4.5.7); Windows→Windows Remote was not tested.</li>
<li>The live UI update download flow was not exercised interactively: manifest parsing, version ordering, URL/SHA-256 rules and build are verified (178 PASS / 0 FAIL).</li></ul></div>''')
        pages[f"desktop{sfx}.html"] = render(ru, f"desktop{sfx}.html", "FluxShell Desktop" if not ru else "FluxShell Desktop для Windows", "Windows desktop terminal, SSH/SFTP, Sync 2.0, Remote and safe updates", body, active="Desktop")

        # ---------- RELAY ----------
        deploy_ru = '''<ol class="steps">
<li><strong>Подготовьте VPS:</strong> Ubuntu 24.04, Docker Engine и Docker Compose v2, DNS A-запись домена на IP сервера.</li>
<li><strong>Разместите исходники:</strong> скачайте архив <code>FluxShell-Relay-1.0.1-src.tar.gz</code> и распакуйте в <code>/opt/fluxshell-relay</code>.</li>
<li><strong>Сгенерируйте конфигурацию:</strong> <code>node scripts/gen-secrets.mjs relay.example.com</code> — создаст <code>.env</code> (chmod 600) со случайным паролем администратора и <code>REGISTRATION_MODE=closed</code>. Секреты не коммитьте и не публикуйте.</li>
<li><strong>Запустите:</strong> <code>docker compose up -d --build</code>. Сервисы: Relay (только внутренняя сеть) и Caddy с автоматическим HTTPS на портах 80/443 для домена из <code>RELAY_DOMAIN</code>.</li>
<li><strong>Проверьте:</strong> <code>curl -fsS https://relay.example.com/healthz</code> → <code>{"status":"ok","db":"ok","version":"1.0.1"}</code>. Админ-панель: <code>https://relay.example.com/admin/</code>.</li>
<li><strong>Смените пароль администратора</strong> после первого входа (API <code>/api/v1/me/password</code>), создайте пользователей или приглашения в админке. Открытая регистрация не включается.</li>
<li><strong>Reverse proxy / нестандартный порт:</strong> Relay можно публиковать через существующий Nginx на отдельном HTTPS-порту, не занимая 80/443 вторым прокси. Прокси должен передавать <code>X-Forwarded-For</code> равным <code>$remote_addr</code>; <code>TRUST_PROXY=1</code> допустим только за доверенным прокси. Админ-маршруты <code>/admin/</code> и <code>/api/admin/</code> рекомендуется ограничить localhost и открывать через SSH-туннель.</li>
<li><strong>Бэкапы:</strong> <code>docker compose exec -T relay node scripts/backup.mjs /data /data/backups</code> (<code>VACUUM INTO</code>) по cron, копии — с шифрованием и правами 600. Логи контейнеров ограничены (json-file, ротация); журналы не содержат секретов.</li>
</ol>'''
        deploy_en = '''<ol class="steps">
<li><strong>Prepare a VPS:</strong> Ubuntu 24.04, Docker Engine and Docker Compose v2, a DNS A record for your domain pointing to the server IP.</li>
<li><strong>Place sources:</strong> download <code>FluxShell-Relay-1.0.1-src.tar.gz</code> and unpack into <code>/opt/fluxshell-relay</code>.</li>
<li><strong>Generate configuration:</strong> <code>node scripts/gen-secrets.mjs relay.example.com</code> creates <code>.env</code> (chmod 600) with a random admin password and <code>REGISTRATION_MODE=closed</code>. Never commit or publish secrets.</li>
<li><strong>Start:</strong> <code>docker compose up -d --build</code>. Services: Relay (internal network only) and Caddy with automatic HTTPS on ports 80/443 for <code>RELAY_DOMAIN</code>.</li>
<li><strong>Verify:</strong> <code>curl -fsS https://relay.example.com/healthz</code> → <code>{"status":"ok","db":"ok","version":"1.0.1"}</code>. Admin UI: <code>https://relay.example.com/admin/</code>.</li>
<li><strong>Change the admin password</strong> after first sign-in (API <code>/api/v1/me/password</code>), create users or invites in the admin UI. Open registration stays disabled.</li>
<li><strong>Reverse proxy / custom port:</strong> Relay can be published through an existing Nginx on a separate HTTPS port without taking 80/443 with a second proxy. The proxy must overwrite <code>X-Forwarded-For</code> with <code>$remote_addr</code>; set <code>TRUST_PROXY=1</code> only behind a trusted proxy. Restrict <code>/admin/</code> and <code>/api/admin/</code> to localhost and use an SSH tunnel.</li>
<li><strong>Backups:</strong> run <code>docker compose exec -T relay node scripts/backup.mjs /data /data/backups</code> (<code>VACUUM INTO</code>) from cron and keep encrypted off-site copies (mode 600). Container logs are rotated (json-file) and contain no secrets.</li>
</ol>'''
        if ru:
            body = hero("FLUXSHELL RELAY · SELF-HOSTED", 'Собственный <em>Relay</em> для Sync 2.0 и Remote',
                "FluxShell Relay 1.0.1 — самостоятельный сервер на Node.js 24 и SQLite без npm-зависимостей: аккаунты, TOTP MFA, закрытая регистрация, лимиты, WebSocket-канал устройств и непрозрачная очередь E2EE-конвертов.",
                link_btn(REL["relay"]["archive"], "Скачать архив исходников 1.0.1", True) + link_btn(REL["relay"]["page"], "Релиз на GitHub") + link_btn(REL["relay"]["sums"], "SHA256SUMS"),
                badge("Alpha · 1.0.1", "alpha") + badge("GPL-3.0-only", "neutral") + badge("E2EE opaque mailbox", "ok"))
            body += section(f'''<div class="grid grid-3">
{card("Аккаунты и доступ", "Пароли scrypt, TOTP MFA, режимы open/invite/closed (по умолчанию closed), приглашения, защита от перебора, отзыв устройств и принудительное отключение.", "⛨")}
{card("Маршрутизация устройств", "WebSocket-канал устройств (исходящие соединения, работает за NAT/CGNAT), непрозрачная очередь сообщений с TTL и подтверждением. Relay не имеет ключей расшифровки.", "⇄")}
{card("Лимиты и эксплуатация", "Лимиты устройств, соединений, трафика, размера и числа сообщений; админ-панель и API, <code>/healthz</code>, резервное копирование <code>VACUUM INTO</code>, Dockerfile/Compose/Caddy, non-root контейнер.", "↻")}
</div>''', "section-alt")
            body += section(f'''<p class="eyebrow">РАЗВЁРТЫВАНИЕ НА VPS</p><h2>Пошаговая инструкция</h2><p class="lead-sm">Пример использует домен <code>relay.example.com</code> — замените его на свой. Конфигурация конкретного сервера, пароли и ключи не публикуются.</p>{deploy_ru}
<div class="notice notice-info"><h3>Проверено и не проверено</h3><p>Проверено: Node-тесты на loopback, кросс-векторы Java↔Node и C#↔Node, публичный HTTPS/WSS на уровне протокола (health, закрытая регистрация, вход, регистрация устройства, WSS auth → hello). <strong>Не проверено:</strong> Docker Compose/Caddy/HTTPS в среде разработки (нет Docker), живой сеанс Android через Relay (нет физического устройства), независимый аудит.</p></div>''')
            body += section(f'''<p class="eyebrow">КЛИЕНТЫ</p><h2>Подключение Android и Windows</h2><div class="grid grid-2"><div class="panel"><h3>Self-hosted Relay</h3><p>В «Сервере подключения» выберите режим <strong>Self-hosted</strong> (или AUTO) и укажите полный HTTPS-адрес, при необходимости с портом: <code>https://relay.example.com:24443</code>. Адрес сохраняется перед входом/регистрацией; пустой URL даёт понятную ошибку <code>relay_not_configured</code>.</p></div><div class="panel"><h3>Каналы и совместимость</h3><p>Android 0.1.0-alpha.4.5.7 (versionCode 32) и Desktop 0.1.0-alpha.8.8 поддерживают нестандартный HTTPS-порт. Relay-аккаунт нужен только для интернет-режимов; LAN-синхронизация и LAN Remote работают без Relay.</p></div></div>''')
        else:
            body = hero("FLUXSHELL RELAY · SELF-HOSTED", 'Your own <em>Relay</em> for Sync 2.0 and Remote',
                "FluxShell Relay 1.0.1 is a standalone Node.js 24 / SQLite server with zero npm dependencies: accounts, TOTP MFA, closed registration, quotas, a WebSocket device channel and an opaque E2EE envelope queue.",
                link_btn(REL["relay"]["archive"], "Download source archive 1.0.1", True) + link_btn(REL["relay"]["page"], "GitHub release") + link_btn(REL["relay"]["sums"], "SHA256SUMS"),
                badge("Alpha · 1.0.1", "alpha") + badge("GPL-3.0-only", "neutral") + badge("E2EE opaque mailbox", "ok"))
            body += section(f'''<div class="grid grid-3">
{card("Accounts & access", "scrypt passwords, TOTP MFA, open/invite/closed modes (closed by default), invites, brute-force lockout, device revoke and forced disconnect.", "⛨")}
{card("Device routing", "WebSocket device channel (outbound connections, works behind NAT/CGNAT), opaque mailbox with TTL and delivery acknowledgements. Relay holds no decryption keys.", "⇄")}
{card("Quotas & operations", "Device, connection, traffic, size and message limits; admin UI/API, <code>/healthz</code>, <code>VACUUM INTO</code> backups, Dockerfile/Compose/Caddy, non-root container.", "↻")}
</div>''', "section-alt")
            body += section(f'''<p class="eyebrow">DEPLOY ON A VPS</p><h2>Step-by-step guide</h2><p class="lead-sm">The example uses <code>relay.example.com</code> — replace it with your domain. Any specific server configuration, passwords and keys are never published.</p>{deploy_en}
<div class="notice notice-info"><h3>Verified and not verified</h3><p>Verified: Node loopback tests, Java↔Node and C#↔Node protocol vectors, protocol-level public HTTPS/WSS (health, closed registration, sign-in, device registration, WSS auth → hello). <strong>Not verified:</strong> Docker Compose/Caddy/HTTPS runtime in the development environment (no Docker), a live Android session via Relay (no physical device), independent security audit.</p></div>''')
            body += section(f'''<p class="eyebrow">CLIENTS</p><h2>Connecting Android and Windows</h2><div class="grid grid-2"><div class="panel"><h3>Self-hosted Relay</h3><p>In Server connection choose <strong>Self-hosted</strong> (or AUTO) and enter the full HTTPS URL, including a non-standard port if needed: <code>https://relay.example.com:24443</code>. The URL is saved before sign-in/registration; an empty URL reports the clear error <code>relay_not_configured</code>.</p></div><div class="panel"><h3>Channels & compatibility</h3><p>Android 0.1.0-alpha.4.5.7 (versionCode 32) and Desktop 0.1.0-alpha.8.8 support non-standard HTTPS ports. A Relay account is only needed for internet modes; LAN sync and LAN Remote work without Relay.</p></div></div>''')
        pages[f"relay{sfx}.html"] = render(ru, f"relay{sfx}.html", "FluxShell Relay 1.0.1" if not ru else "FluxShell Relay 1.0.1 — self-hosted", "Self-hosted Relay: accounts, TOTP MFA, E2EE opaque mailbox, deployment guide", body, active="Relay")

        # ---------- DOWNLOAD ----------
        if ru:
            body = hero("СКАЧИВАНИЕ", 'Актуальные версии <em>FluxShell</em>',
                "Подписанные артефакты публикуются в GitHub Releases репозитория FluxShell/fluxshell-releases. Все сборки — предварительные Alpha. Все кнопки ниже ведут на реальные опубликованные файлы.",
                link_btn(RELEASES + "/releases", "Все релизы на GitHub") + link_btn(f"{APP}/releases", "Релизы исходников"),
                badge("Android 0.1.0-alpha.4.5.7", "alpha") + badge("Windows 0.1.0-alpha.8.8", "alpha") + badge("Relay 1.0.1", "alpha"))
            body += section(update_cards(True))
            body += section(f'''<p class="eyebrow">АВТООБНОВЛЕНИЯ</p><h2>Манифесты и каналы</h2>
<div class="grid grid-2"><div class="panel"><h3>Android · FluxUpdater</h3><p>Совместимый endpoint: <code>{REPO_BASE}app-update.json</code> (channel <code>alpha</code>, versionCode 30). Явные каналы: <code>app-update-alpha.json</code>, <code>app-update-stable.json</code> (stable пока <code>available:false</code>). Индекс: <code>update-channels.json</code>. Проверяются размер, SHA-256, версия, пакет и сертификат подписи; установка — только с подтверждением. В F-Droid-сборке self-update отключён.</p></div>
<div class="panel"><h3>Windows · Desktop</h3><p>Манифесты: <code>desktop-update-alpha.json</code>, <code>desktop-update-stable.json</code> (stable пока недоступен), индекс <code>update-channels.json</code>. Desktop 0.1.0-alpha.8.8+ проверяет обновления по HTTPS, сверяет SHA-256 и никогда не устанавливает обновления без вашего действия.</p></div></div>
<p class="note">Схема манифестов: <a href="{APP}/blob/main/docs/UPDATE-MANIFESTS.md">docs/UPDATE-MANIFESTS.md</a>.</p>''', "section-alt")
            body += section(f'''<div class="notice notice-info"><h3>Проверка подлинности</h3><ul>
<li><strong>Android APK:</strong> подписан существующим сертификатом FluxShell (SHA-256 <code>{REL["android"]["cert"]}</code>). Проверка: <code>apksigner verify --print-certs FluxShell-0.1.0-alpha.4.5.7-arm64.apk</code>.</li>
<li><strong>Windows Setup.exe:</strong> alpha-установщики не имеют Authenticode; проверьте SHA-256 по <code>SHA256SUMS.txt</code> и странице релиза. Начиная с 8.4 приложение проверяет SHA-256 загружаемого обновления.</li>
<li><strong>Relay:</strong> архив исходников без <code>.env</code>, баз данных и ключей; проверьте SHA-256 и соберите образ локально/в Docker.</li></ul></div>''')
        else:
            body = hero("DOWNLOAD", 'Latest <em>FluxShell</em> releases',
                "Signed artifacts are published in GitHub Releases of FluxShell/fluxshell-releases. All builds are pre-release Alpha. Every button below points to a real published file.",
                link_btn(RELEASES + "/releases", "All GitHub releases") + link_btn(f"{APP}/releases", "Source releases"),
                badge("Android 0.1.0-alpha.4.5.7", "alpha") + badge("Windows 0.1.0-alpha.8.8", "alpha") + badge("Relay 1.0.1", "alpha"))
            body += section(update_cards(False))
            body += section(f'''<p class="eyebrow">AUTO-UPDATES</p><h2>Manifests and channels</h2>
<div class="grid grid-2"><div class="panel"><h3>Android · FluxUpdater</h3><p>Compatible endpoint: <code>{REPO_BASE}app-update.json</code> (channel <code>alpha</code>, versionCode 30). Explicit channels: <code>app-update-alpha.json</code>, <code>app-update-stable.json</code> (stable currently <code>available:false</code>). Index: <code>update-channels.json</code>. Size, SHA-256, version, package and signing certificate are verified; installation requires confirmation. F-Droid builds disable self-update.</p></div>
<div class="panel"><h3>Windows · Desktop</h3><p>Manifests: <code>desktop-update-alpha.json</code>, <code>desktop-update-stable.json</code> (stable not available yet), index <code>update-channels.json</code>. Desktop 0.1.0-alpha.8.8+ checks updates over HTTPS, verifies SHA-256 and never installs without your action.</p></div></div>
<p class="note">Manifest schema: <a href="{APP}/blob/main/docs/UPDATE-MANIFESTS.md">docs/UPDATE-MANIFESTS.md</a>.</p>''', "section-alt")
            body += section(f'''<div class="notice notice-info"><h3>Authenticity checks</h3><ul>
<li><strong>Android APK:</strong> signed with the existing FluxShell certificate (SHA-256 <code>{REL["android"]["cert"]}</code>). Verify: <code>apksigner verify --print-certs FluxShell-0.1.0-alpha.4.5.7-arm64.apk</code>.</li>
<li><strong>Windows Setup.exe:</strong> alpha installers are not Authenticode-signed; verify SHA-256 against <code>SHA256SUMS.txt</code> and the release page. Starting with 8.4 the app verifies SHA-256 of downloaded updates.</li>
<li><strong>Relay:</strong> source archive without <code>.env</code>, databases or keys; verify SHA-256 and build the image locally/in Docker.</li></ul></div>''')
        pages[f"download{sfx}.html"] = render(ru, f"download{sfx}.html", "Скачать FluxShell" if ru else "Download FluxShell", "Download Android APK, Windows Setup and Relay source archive with SHA-256", body, active="Скачать" if ru else "Download")

        # ---------- DOCS / INSTALL & SETUP ----------
        if ru:
            body = hero("ДОКУМЕНТАЦИЯ", 'Установка и <em>настройка</em>',
                "Краткие инструкции по установке, настройке SSH/SFTP, Sync 2.0, Remote и самостоятельного Relay. Полная документация — в репозитории исходников.",
                link_btn(f"{APP}/tree/main/docs", "Документация в GitHub") + link_btn(APP + "/blob/main/docs/USER-GUIDE.md", "Руководство пользователя") + link_btn(ISSUES, "Задать вопрос / Issues"))
            body += section(f'''<div class="grid grid-2">
<div class="panel"><h3>Android: быстрый старт</h3><ol class="steps"><li>Скачайте и установите подписанный APK 0.1.0-alpha.4.5.7 из <a href="download.html">раздела загрузки</a>.</li><li>Откройте SSH-центр, создайте профиль (хост, порт, пользователь, ключ/пароль/SSH Agent), при необходимости включите ProxyJump и tmux.</li><li>Для синхронизации: «Устройства» → привязка по QR/коду → сверьте SAS на обоих устройствах → выберите категории.</li><li>Для Self-hosted Relay: «Сервер подключения» → Self-hosted/AUTO → полный HTTPS-адрес (можно с портом) → «Войти».</li><li>Для Remote: на Windows включите удалённое управление и выдайте разрешения устройству; каждый сеанс подтверждается на ПК.</li></ol></div>
<div class="panel"><h3>Windows: быстрый старт</h3><ol class="steps"><li>Скачайте <code>FluxShell-0.1.0-alpha.8.8-Setup-x64.exe</code>, сверьте SHA-256 и установите.</li><li>Терминал: выберите PowerShell/CMD/WSL; при необходимости SSH/SFTP и tmux-сессии.</li><li>Flux AI: настройте Codex/OpenCode или OpenAI-совместимый API с собственным ключом (DPAPI).</li><li>Sync 2.0/Remote: «Устройства» и «Сервер подключения» — LAN или Relay; подтвердите SAS и разрешения.</li><li>Обновления: «Настройки → Обновления», канал Alpha/Stable, скачивание и проверка SHA-256 по вашему действию.</li></ol></div>
<div class="panel"><h3>SSH, SFTP, tmux, ProxyJump</h3><p>Профили поддерживают группы, избранное, KeepAlive, тайм-ауты, переподключение и постоянные tmux-сессии. SFTP-клиент: двухпанельный менеджер, очередь передач, отмена/повтор, редактор. ProxyJump настраивается цепочкой jump-хостов в профиле.</p></div>
<div class="panel"><h3>Sync 2.0 · E2EE</h3><p>Категории: профили и метаданные ключей, настройки терминала/оформления, пароли SSH и парольные фразы (отдельное согласие). Приватные SSH-ключи и AI-ключи не передаются. Конфликты и массовые удаления требуют решения пользователя. Подробно: <a href="{APP}/blob/main/docs/SYNC-PROTOCOL-V2.md">SYNC-PROTOCOL-V2.md</a>.</p></div>
<div class="panel"><h3>FluxShell Remote</h3><p>По умолчанию выключен. Включается на Windows; разрешения выдаются конкретному доверенному устройству. Транспорт: LAN (TLS 47824) или Relay (E2EE поверх WSS). Каждый сеанс требует подтверждения на ПК; индикатор и кнопка отключения всегда видимы. Unattended-доступ отсутствует.</p></div>
<div class="panel"><h3>Self-hosted Relay на VPS</h3><p>Полная пошаговая инструкция — на странице <a href="relay.html">FluxShell Relay</a>: Ubuntu 24.04, Docker Compose + Caddy (автоматический HTTPS), закрытая регистрация, gen-secrets, резервное копирование, ограничения ресурсов и рекомендации для reverse proxy.</p></div>
</div>''', "section-alt")
            body += section(f'''<p class="eyebrow">ССЫЛКИ НА ДОКУМЕНТАЦИЮ</p><h2>Материалы в репозитории</h2><div class="link-grid">
<a href="{APP}/blob/main/README.md">README (RU/EN)</a><a href="{APP}/blob/main/docs/ARCHITECTURE.md">Архитектура</a><a href="{APP}/blob/main/docs/THREAT-MODEL.md">Модель угроз</a><a href="{APP}/blob/main/docs/SECURITY-REPORT.md">Отчёт по безопасности</a><a href="{APP}/blob/main/docs/TEST-REPORT.md">Отчёт о тестировании</a><a href="{APP}/blob/main/docs/UPDATE-MANIFESTS.md">Манифесты обновлений</a><a href="{APP}/blob/main/docs/BUILDING.md">Сборка из исходников</a><a href="{APP}/blob/main/docs/fdroid/README.md">F-Droid</a><a href="{ORG}/fluxshell-repository">APT-репозиторий</a></div>''')
        else:
            body = hero("DOCUMENTATION", 'Install and <em>set up</em>',
                "Short guides for installation, SSH/SFTP, Sync 2.0, Remote and a self-hosted Relay. Full documentation lives in the source repository.",
                link_btn(f"{APP}/tree/main/docs", "Documentation on GitHub") + link_btn(APP + "/blob/main/docs/USER-GUIDE.md", "User guide") + link_btn(ISSUES, "Ask a question / Issues"))
            body += section(f'''<div class="grid grid-2">
<div class="panel"><h3>Android: quick start</h3><ol class="steps"><li>Download and install the signed APK 0.1.0-alpha.4.5.7 from <a href="download-en.html">Downloads</a>.</li><li>Open the SSH hub, create a profile (host, port, user, key/password/SSH Agent), optionally enable ProxyJump and tmux.</li><li>To sync: Devices → pair by QR/code → compare SAS on both devices → choose categories.</li><li>Self-hosted Relay: Server connection → Self-hosted/AUTO → full HTTPS URL (port allowed) → Sign in.</li><li>Remote: enable remote control on Windows and grant permissions to the device; every session requires confirmation on the PC.</li></ol></div>
<div class="panel"><h3>Windows: quick start</h3><ol class="steps"><li>Download <code>FluxShell-0.1.0-alpha.8.8-Setup-x64.exe</code>, verify SHA-256 and install.</li><li>Terminal: choose PowerShell/CMD/WSL; optionally configure SSH/SFTP and tmux sessions.</li><li>Flux AI: configure Codex/OpenCode or an OpenAI-compatible API with your own key (DPAPI).</li><li>Sync 2.0/Remote: Devices and Server connection — LAN or Relay; confirm SAS and permissions.</li><li>Updates: Settings → Updates, Alpha/Stable channel, user-initiated download and SHA-256 verification.</li></ol></div>
<div class="panel"><h3>SSH, SFTP, tmux, ProxyJump</h3><p>Profiles support groups, favorites, KeepAlive, timeouts, reconnect and persistent tmux sessions. SFTP client: dual-pane manager, transfer queue, cancel/retry, editor. ProxyJump is configured as a chain of jump hosts in the profile.</p></div>
<div class="panel"><h3>Sync 2.0 · E2EE</h3><p>Categories: profiles and key metadata, terminal/appearance settings, SSH passwords and key passphrases (separate consent). Private SSH keys and AI keys are never transferred. Conflicts and mass deletions require user decisions. Details: <a href="{APP}/blob/main/docs/SYNC-PROTOCOL-V2.md">SYNC-PROTOCOL-V2.md</a>.</p></div>
<div class="panel"><h3>FluxShell Remote</h3><p>Off by default. Enabled on Windows; permissions are granted per trusted device. Transport: LAN (TLS 47824) or Relay (E2EE over WSS). Every session requires confirmation on the PC; the indicator and disconnect button are always visible. Unattended access is not available.</p></div>
<div class="panel"><h3>Self-hosted Relay on a VPS</h3><p>Full step-by-step guide on the <a href="relay-en.html">FluxShell Relay</a> page: Ubuntu 24.04, Docker Compose + Caddy (automatic HTTPS), closed registration, gen-secrets, backups, resource limits and reverse-proxy guidance.</p></div>
</div>''', "section-alt")
            body += section(f'''<p class="eyebrow">DOCUMENTATION LINKS</p><h2>Repository materials</h2><div class="link-grid">
<a href="{APP}/blob/main/README.md">README (RU/EN)</a><a href="{APP}/blob/main/docs/ARCHITECTURE.md">Architecture</a><a href="{APP}/blob/main/docs/THREAT-MODEL.md">Threat model</a><a href="{APP}/blob/main/docs/SECURITY-REPORT.md">Security report</a><a href="{APP}/blob/main/docs/TEST-REPORT.md">Test report</a><a href="{APP}/blob/main/docs/UPDATE-MANIFESTS.md">Update manifests</a><a href="{APP}/blob/main/docs/BUILDING.md">Building from source</a><a href="{APP}/blob/main/docs/fdroid/README.md">F-Droid</a><a href="{ORG}/fluxshell-repository">APT repository</a></div>''')
        pages[f"docs{sfx}.html"] = render(ru, f"docs{sfx}.html", "Установка и настройка" if ru else "Install and setup", "FluxShell installation, setup and documentation links", body, active="Установка" if ru else "Install & setup")

        # ---------- CHANGELOG ----------
        if ru:
            entries = [
                ("Desktop 0.1.0-alpha.8.8", "2026-12-20", "Graphite Emerald UI/UX 2.0: компактные кнопки, поля и карточки; адаптивные экраны 1024×768–1920×1080; обновлённая форма Relay (отдельные вход, регистрация, MFA, показ пароля); подписи и копирование отпечатка в привязке; показ паролей в профиле SSH. 178 PASS / 0 FAIL; установлен поверх 8.7 с сохранением данных.", "desktop-v0.1.0-alpha.8.8"),
                ("Android 0.1.0-alpha.4.5.7", "2026-12-21", "UI/UX 2.1: исправлены невидимые кнопки (одинаковый цвет текста и фона в FluxSftpUi.action), введены единые primary/secondary/danger-стили; компактные карточки, вкладки и панели действий; FluxDialog стилизует поля, спиннеры и кнопки; диалог ED25519 без старой подчёркнутой формы; диагностика Docker/Podman/tmux без автоустановки. 247 тестов, проверка тёмной/светлой тем на iQOO I2405.", "v0.1.0-alpha.4.5.7"),
                ("Android 0.1.0-alpha.4.5.6", "2026-12-20", "Graphite Emerald UI/UX 2.0: палитра приведена к Desktop, все внутренние диалоги переведены на FluxDialog со светлой/тёмной темой и прокруткой; форма Relay разделена на вход/регистрацию/MFA с показом пароля; адаптивные кнопки и подписи полей; UI проверен на iQOO I2405 (Android 15).", "v0.1.0-alpha.4.5.6"),
                ("Desktop 0.1.0-alpha.8.7", "2026-12-20", "Исправлено создание нового SSH-профиля (ProxyJump при existing == null), Relay too_many_connections/admin_disconnect/ожидание hello. Реальные Sync 2.0 и Remote через Relay — PASS.", "desktop-v0.1.0-alpha.8.7"),
                ("Android 0.1.0-alpha.4.5.5", "2026-12-20", "Relay: обработка too_many_connections/auth_failed, автопереподключение при admin_disconnect, ожидание WSS hello 12 с. Реальные Sync 2.0 и Remote через Relay на физическом устройстве — PASS.", "v0.1.0-alpha.4.5.5"),
                ("Desktop 0.1.0-alpha.8.4", "2026-12-20", "Безопасная проверка обновлений: каналы Alpha/Stable, HTTPS-манифест без редиректов, SHA-256 установщика, уведомление при запуске, без автоустановки. 178 PASS / 0 FAIL.", "desktop-v0.1.0-alpha.8.4"),
                ("Android 0.1.0-alpha.4.5.4", "2026-12-20", "Исправлена ошибка https_required при входе в Self-hosted Relay: URL сохраняется перед входом, пустой URL → relay_not_configured, нестандартный HTTPS-порт, сброс старых credentials при смене URL. versionCode 30; подписан существующим сертификатом. FluxRelayUrlTest 4/4 PASS.", "v0.1.0-alpha.4.5.4"),
                ("Desktop 0.1.0-alpha.8.3", "2026-12-19", "Сохранение введённого адреса Relay перед действиями; унификация поведения с Android; 164 PASS.", "desktop-v0.1.0-alpha.8.3"),
                ("Android 0.1.0-alpha.4.5.3", "2026-12-19", "Исправлено «unknown_operation» в Remote: отдельный порт Remote 47824 (sync 47823 не изменён). Диагностика Remote без секретов, понятные ошибки.", None),
                ("Desktop 0.1.0-alpha.8.2", "2026-12-19", "Remote-хост сообщает remotePort 47824 при привязке; диагностика Remote; IRemoteHostShell и изолированный интеграционный хост.", None),
                ("Relay 1.0.0", "2026-12-19", "Первый выпуск самостоятельного FluxShell Relay: аккаунты scrypt, TOTP MFA, лимиты, WebSocket-канал устройств, непрозрачная очередь E2EE-конвертов, админ-панель, healthcheck, бэкапы, Docker Compose + Caddy.", "relay-v1.0.0"),
                ("Relay 1.0.1", "2026-12-20", "Исправлена утечка WSS-соединений (hub.online): закрытые сокеты не удалялись, что приводило к too_many_connections и relay_offline. 14/14 тестов.", "relay-v1.0.1"),
                ("Desktop 0.1.0-alpha.8.1 / Android 4.5.2", "2026-12-19", "Исправление привязки Android↔Windows (pid, подтверждение, SAS, понятные ошибки), новый интерфейс привязки, встроенное руководство «Помощь» (28 статей RU/EN).", None),
                ("Android 0.1.0-alpha.4.5.1 / Desktop 0.1.0-alpha.8.0", "2026-12-19", "Sync 2.0 E2EE и FluxShell Remote: рабочий стол, жесты, терминал, файлы, мониторинг, процессы, питание; Relay 1.0.0.", None),
            ]
            def rel_link(tag, label):
                return f'<p><a class="text-link" href="{RELEASES}/releases/tag/{tag}">{label}</a></p>' if tag else ''
            rows = "".join(f'<article class="changelog-item"><div class="ch-top"><h3>{t}</h3><span class="meta">{d}</span></div><p>{txt}</p>{rel_link(tag, "Релиз на GitHub →")}</article>' for t,d,txt,tag in entries)
            body = hero("ИСТОРИЯ ОБНОВЛЕНИЙ", 'Что нового в <em>FluxShell</em>', "Ключевые изменения Android, Windows и Relay. Полная история и все прошлые релизы сохранены на GitHub.", link_btn(RELEASES + "/releases", "Релизы fluxshell-releases") + link_btn(APP + "/releases", "Релизы исходников"))
            body += section(rows)
        else:
            entries = [
                ("Desktop 0.1.0-alpha.8.8", "2026-12-20", "Graphite Emerald UI/UX 2.0: compact buttons, fields and cards; adaptive 1024×768–1920×1080 screens; reworked Relay form (separate sign-in, registration, MFA, show password); labeled pairing fields and fingerprint copy; show/hide secrets in SSH profile. 178 PASS / 0 FAIL; installed over 8.7 keeping data.", "desktop-v0.1.0-alpha.8.8"),
                ("Android 0.1.0-alpha.4.5.7", "2026-12-21", "UI/UX 2.1: fixed invisible buttons (same text and background colour in FluxSftpUi.action), unified primary/secondary/danger button styles; compact cards, tabs and action panels; FluxDialog styles inputs, spinners and buttons; reworked ED25519 dialog; Docker/Podman/tmux diagnostics without auto-install. 247 tests, dark/light theme check on iQOO I2405.", "v0.1.0-alpha.4.5.7"),
                ("Android 0.1.0-alpha.4.5.6", "2026-12-20", "Graphite Emerald UI/UX 2.0: palette aligned with Desktop, all internal dialogs moved to FluxDialog with light/dark theme and scrolling; Relay form split into sign-in/registration/MFA with show password; adaptive buttons and field labels; UI checked on iQOO I2405 (Android 15).", "v0.1.0-alpha.4.5.6"),
                ("Desktop 0.1.0-alpha.8.7", "2026-12-20", "Fixed new SSH profile creation (ProxyJump when existing == null), Relay too_many_connections/admin_disconnect/wait for hello. Real Sync 2.0 and Remote over Relay — PASS.", "desktop-v0.1.0-alpha.8.7"),
                ("Android 0.1.0-alpha.4.5.5", "2026-12-20", "Relay: handle too_many_connections/auth_failed, reconnect after admin_disconnect, wait up to 12s for WSS hello. Real Sync 2.0 and Remote over Relay on a physical device — PASS.", "v0.1.0-alpha.4.5.5"),
                ("Desktop 0.1.0-alpha.8.4", "2026-12-20", "Safe update checks: Alpha/Stable channels, HTTPS manifest without redirects, installer SHA-256, startup notification, no automatic install. 178 PASS / 0 FAIL.", "desktop-v0.1.0-alpha.8.4"),
                ("Android 0.1.0-alpha.4.5.4", "2026-12-20", "Fixed https_required on Self-hosted Relay sign-in: URL is saved before sign-in, empty URL → relay_not_configured, non-standard HTTPS port, old credentials reset on URL change. versionCode 30; signed with the existing certificate. FluxRelayUrlTest 4/4 PASS.", "v0.1.0-alpha.4.5.4"),
                ("Desktop 0.1.0-alpha.8.3", "2026-12-19", "Typed Relay URL is saved before actions; unified behavior with Android; 164 PASS.", "desktop-v0.1.0-alpha.8.3"),
                ("Android 0.1.0-alpha.4.5.3", "2026-12-19", "Fixed Remote unknown_operation: dedicated Remote port 47824 (sync 47823 unchanged). No-secrets Remote diagnostics, clear errors.", None),
                ("Desktop 0.1.0-alpha.8.2", "2026-12-19", "Remote host advertises remotePort 47824 during pairing; Remote diagnostics; IRemoteHostShell and isolated integration host.", None),
                ("Relay 1.0.0", "2026-12-19", "First release of standalone FluxShell Relay: scrypt accounts, TOTP MFA, quotas, WebSocket device channel, opaque E2EE envelope queue, admin UI, healthcheck, backups, Docker Compose + Caddy.", "relay-v1.0.0"),
                ("Relay 1.0.1", "2026-12-20", "Fixed WSS connection leak (hub.online): closed sockets were never removed, causing too_many_connections and relay_offline. 14/14 tests.", "relay-v1.0.1"),
                ("Desktop 0.1.0-alpha.8.1 / Android 4.5.2", "2026-12-19", "Android↔Windows pairing fixes (pid, confirmation wait, SAS, clear errors), new pairing UI, built-in offline Help guide (28 articles RU/EN).", None),
                ("Android 0.1.0-alpha.4.5.1 / Desktop 0.1.0-alpha.8.0", "2026-12-19", "Sync 2.0 E2EE and FluxShell Remote: desktop, gestures, terminal, files, monitoring, processes, power; Relay 1.0.0.", None),
            ]
            def rel_link(tag, label):
                return f'<p><a class="text-link" href="{RELEASES}/releases/tag/{tag}">{label}</a></p>' if tag else ''
            rows = "".join(f'<article class="changelog-item"><div class="ch-top"><h3>{t}</h3><span class="meta">{d}</span></div><p>{txt}</p>{rel_link(tag, "GitHub release →")}</article>' for t,d,txt,tag in entries)
            body = hero("CHANGELOG", 'What is new in <em>FluxShell</em>', "Key changes across Android, Windows and Relay. Full history and all previous releases remain on GitHub.", link_btn(RELEASES + "/releases", "fluxshell-releases releases") + link_btn(APP + "/releases", "Source releases"))
            body += section(rows)
        pages[f"changelog{sfx}.html"] = render(ru, f"changelog{sfx}.html", "История обновлений" if ru else "Changelog", "FluxShell release history", body, active="Обновления" if ru else "Changelog")

        # ---------- FAQ ----------
        if ru:
            faq = [
                ("Что такое FluxShell?", "FluxShell — терминал, SSH/SFTP-клиент, рабочее пространство разработчика и средство удалённого управления для Android и Windows, основанное на Termux (GPL-3.0-only). Без рекламы, обязательной регистрации и платных подписок."),
                ("Какие версии актуальны?", "Android 0.1.0-alpha.4.5.7 (versionCode 32), FluxShell Desktop 0.1.0-alpha.8.8 (Windows x64; предыдущая 8.3 также доступна), FluxShell Relay 1.0.1. Все сборки — предварительные Alpha."),
                ("Нужна ли регистрация?", "Нет для локального терминала, LAN-синхронизации и LAN Remote. Аккаунт Relay нужен только для интернет-режимов (Cloud или self-hosted Relay)."),
                ("Как работает автообновление Android?", "Встроенный FluxUpdater читает HTTPS-манифест app-update.json (schema 1, обратная совместимость), проверяет SHA-256, версию, пакет и сертификат подписи APK и предлагает установку только после подтверждения. Каналы Alpha и Stable разделены; stable пока не выпущен. В F-Droid-сборке self-update отключён."),
                ("Как работает автообновление Windows?", "В FluxShell Desktop 0.1.0-alpha.8.8+ откройте «Настройки → Обновления», выберите канал Alpha или Stable. Манифест загружается только по HTTPS с официального адреса без редиректов; установщик скачивается только по кнопке, сохраняется в %LOCALAPPDATA%\\FluxShell\\updates и проверяется по SHA-256. Автоматической установки нет."),
                ("Установщик Windows не подписан — это безопасно?", "Alpha-установщики не имеют Authenticode-подписи. Всегда сверяйте SHA-256 файла с SHA256SUMS.txt и страницей релиза. Начиная с 8.4 приложение проверяет SHA-256 загружаемого обновления и показывает наличие подписи. Независимый аудит не проводился."),
                ("Можно ли использовать свой Relay с нестандартным HTTPS-портом?", "Да. В клиентах выберите Self-hosted (или AUTO) и укажите полный URL, например https://relay.example.com:24443. Android 0.1.0-alpha.4.5.7 и Desktop 0.1.0-alpha.8.8 сохраняют адрес с портом; при смене адреса старые Relay-сессии сбрасываются."),
                ("Почему ошибка relay_not_configured / https_required?", "relay_not_configured означает, что не выбран режим Self-hosted/AUTO или не указан HTTPS-адрес Relay. https_required остаётся для внешних не-HTTPS адресов. В Android 4.5.4 исправлена ошибка, когда вход выполнялся с несохранённым пустым URL."),
                ("Живой сеанс Android через Relay подтверждён?", "Да, в изолированной QA-сборке 4.5.5 на физическом устройстве iQOO I2405 проверены Sync 2.0 Android↔Windows (двустороннее применение профилей) и Remote Android→Windows через публичный Relay. Windows→Windows Remote, live MFA/приглашения/лимиты и часть разделов Android UI пока не проверялись."),
                ("Безопасны ли Sync 2.0 и Remote?", "Sync 2.0 и Remote используют E2EE v2 (ECDSA P-256, ECDH + HKDF-SHA256, AES-256-GCM), ключи устройства защищены DPAPI/Android Keystore, привязка подтверждается SAS, каждый Remote-сеанс требует подтверждения на ПК. Relay видит только непрозрачные конверты и метаданные. Подробности — в разделе «Безопасность»."),
                ("Где исходники, документация и сообщения об ошибках?", "Исходники: github.com/FluxShell/fluxshell-app. Документация: папка docs и раздел «Установка». Ошибки и предложения: GitHub Issues. Релизы: github.com/FluxShell/fluxshell-releases/releases."),
            ]
        else:
            faq = [
                ("What is FluxShell?", "FluxShell is a terminal, SSH/SFTP client, developer workspace and remote control tool for Android and Windows based on Termux (GPL-3.0-only), with no ads, mandatory registration or paid subscriptions."),
                ("What are the current versions?", "Android 0.1.0-alpha.4.5.7 (versionCode 32), FluxShell Desktop 0.1.0-alpha.8.8 (Windows x64; previous 8.3 is also available), FluxShell Relay 1.0.1. All builds are pre-release Alpha."),
                ("Is registration required?", "No for the local terminal, LAN sync and LAN Remote. A Relay account is only needed for internet modes (Cloud or a self-hosted Relay)."),
                ("How do Android auto-updates work?", "The built-in FluxUpdater reads the HTTPS manifest app-update.json (schema 1, backward compatible), verifies SHA-256, version, package and APK signing certificate, and offers installation only after confirmation. Alpha and Stable channels are separated; Stable has no release yet. F-Droid builds disable self-update."),
                ("How do Windows auto-updates work?", "In FluxShell Desktop 0.1.0-alpha.8.8+ open Settings → Updates and select Alpha or Stable. The manifest is fetched only over HTTPS from the official origin without redirects; the installer is downloaded only by button click, stored in %LOCALAPPDATA%\\FluxShell\\updates and verified by SHA-256. There is no automatic installation."),
                ("The Windows installer is unsigned — is that safe?", "Alpha installers have no Authenticode signature. Always compare the file SHA-256 with SHA256SUMS.txt and the release page. Starting with 8.4 the app verifies the downloaded update SHA-256 and reports signature presence. No independent audit has been performed."),
                ("Can I use my own Relay on a non-standard HTTPS port?", "Yes. Choose Self-hosted (or AUTO) in clients and enter the full URL, e.g. https://relay.example.com:24443. Android 0.1.0-alpha.4.5.7 and Desktop 0.1.0-alpha.8.8 preserve the URL and port; old Relay sessions are reset when the URL changes."),
                ("Why relay_not_configured / https_required?", "relay_not_configured means Self-hosted/AUTO mode is not selected or the HTTPS Relay URL is missing. https_required remains for external non-HTTPS URLs. Android 4.5.4 fixed sign-in using an unsaved empty URL."),
                ("Is a live Android session via Relay confirmed?", "Yes, in an isolated QA builds 4.5.5 (Sync/Remote) / 4.5.7 (UI 2.1) on a physical iQOO I2405 device: Sync 2.0 Android↔Windows (bidirectional profile apply) and Remote Android→Windows over public Relay were tested. Windows→Windows Remote, live MFA/invites/limits and parts of Android UI are not yet covered."),
                ("Are Sync 2.0 and Remote secure?", "Sync 2.0 and Remote use E2EE v2 (ECDSA P-256, ECDH + HKDF-SHA256, AES-256-GCM); device keys are protected by DPAPI/Android Keystore, pairing requires SAS confirmation and every Remote session requires confirmation on the PC. Relay sees only opaque envelopes and metadata. See the Security section."),
                ("Where are sources, docs and issue tracking?", "Sources: github.com/FluxShell/fluxshell-app. Documentation: the docs folder and the Install & setup section. Bugs and ideas: GitHub Issues. Releases: github.com/FluxShell/fluxshell-releases/releases."),
            ]
        faq_html = "".join(f'<details class="faq-item"><summary>{q}</summary><p>{e(a)}</p></details>' for q,a in faq)
        body = hero("FAQ", 'Частые <em>вопросы</em>' if ru else 'Frequently asked <em>questions</em>', "Коротко о версиях, обновлениях, Relay, безопасности и статусе проверок." if ru else "Short answers about versions, updates, Relay, security and verification status.") + section(faq_html)
        pages[f"faq{sfx}.html"] = render(ru, f"faq{sfx}.html", "FAQ" , "FluxShell FAQ", body, active="FAQ")

        # ---------- SECURITY ----------
        if ru:
            body = hero("БЕЗОПАСНОСТЬ", 'Безопасность <em>по умолчанию</em>',
                "FluxShell не ослабляет HTTPS, E2EE и ограничения доступа. Секреты не публикуются в репозиториях, релизах и на сайте.",
                link_btn(APP + "/blob/main/SECURITY.md", "Политика безопасности") + link_btn(APP + "/blob/main/docs/THREAT-MODEL.md", "Модель угроз") + link_btn(ISSUES, "Сообщить об уязвимости"))
            body += section(f'''<div class="grid grid-2">
{card("E2EE v2 (Sync 2.0 и Remote)", "ECDSA P-256 (подписи), ECDH P-256 + HKDF-SHA256 (ключи), AES-256-GCM (шифрование), раздельные ключи по назначению (sync/remote/control/pairing), TLS 1.2/1.3 с проверкой сертификатов, защита от повторов. Relay хранит и пересылает только непрозрачные зашифрованные конверты.", "⛨")}
{card("Ключи устройства", "Windows — DPAPI (CurrentUser), Android — Android Keystore. Пароли Relay — scrypt, MFA — TOTP, защита от перебора, отзыв устройств. Приватные SSH-ключи и AI-ключи никогда не синхронизируются.", "⚿")}
{card("Привязка и Remote", "Одноразовый 6-значный код (5 минут), взаимное SAS-подтверждение (3+3 цифры), несовпадение SAS отклоняет привязку. Remote выключен по умолчанию, права выдаются конкретному устройству, каждый сеанс подтверждается на управляемом ПК; unattended-доступ отсутствует.", "▣")}
{card("Обновления", "Android: HTTPS-манифест, SHA-256, versionCode/versionName, packageName и сертификат подписи APK; установка после подтверждения; F-Droid-сборка без self-update. Windows: HTTPS-манифест без редиректов, официальный URL, размер и SHA-256 установщика; без автоустановки.", "↻")}
{card("Диагностика без секретов", "Журнал Remote содержит только порты, транспорт, операции, решения и коды ошибок — без паролей, ключей, содержимого экрана, файлов и буфера обмена. Манифесты обновлений не содержат секретов.", "◎")}
{card("Честные ограничения", "Независимый аудит безопасности не проводился; физическое Android-устройство и живой сеанс через Relay не проверялись; alpha-установщики Windows не подписаны Authenticode (проверяйте SHA-256); Docker Compose/Caddy/HTTPS не запускались в среде разработки.", "!", badge("Важно", "warn"))}
</div>''', "section-alt")
            body += section(f'''<div class="notice notice-info"><h3>Сообщение об уязвимости</h3><p>Не открывайте публичные issue для проблем безопасности. Используйте приватные GitHub Security Advisories в репозитории <a href="{APP}/security/advisories/new">fluxshell-app</a> и только изолированные тестовые данные. Подробнее: <a href="{APP}/blob/main/SECURITY.md">SECURITY.md</a>, <a href="{APP}/blob/main/docs/SECURITY-REPORT.md">SECURITY-REPORT.md</a>, <a href="{APP}/blob/main/docs/THREAT-MODEL.md">THREAT-MODEL.md</a>.</p></div>''')
        else:
            body = hero("SECURITY", 'Secure by <em>default</em>',
                "FluxShell does not weaken HTTPS, E2EE or access restrictions. Secrets are never published in repositories, releases or this website.",
                link_btn(APP + "/blob/main/SECURITY.md", "Security policy") + link_btn(APP + "/blob/main/docs/THREAT-MODEL.md", "Threat model") + link_btn(ISSUES, "Report a vulnerability"))
            body += section(f'''<div class="grid grid-2">
{card("E2EE v2 (Sync 2.0 and Remote)", "ECDSA P-256 signatures, ECDH P-256 + HKDF-SHA256 key agreement, AES-256-GCM encryption, purpose-separated keys (sync/remote/control/pairing), TLS 1.2/1.3 with certificate validation, replay protection. Relay stores and forwards only opaque encrypted envelopes.", "⛨")}
{card("Device keys", "Windows — DPAPI (CurrentUser); Android — Android Keystore. Relay passwords use scrypt, MFA uses TOTP, brute-force lockout and device revoke. Private SSH keys and AI keys are never synced.", "⚿")}
{card("Pairing and Remote", "One-time 6-digit code (5 min), mutual SAS comparison (3+3 digits); SAS mismatch rejects pairing. Remote is off by default, permissions are per trusted device, every session requires confirmation on the managed PC; no unattended access.", "▣")}
{card("Updates", "Android: HTTPS manifest, SHA-256, versionCode/versionName, packageName and APK signing certificate; install only after confirmation; F-Droid build has no self-update. Windows: HTTPS manifest without redirects, official URL, installer size and SHA-256; no automatic install.", "↻")}
{card("No-secrets diagnostics", "Remote log stores only ports, transport, operations, decisions and error codes — never passwords, keys, screen/file or clipboard content. Update manifests contain no secrets.", "◎")}
{card("Honest limitations", "No independent security audit yet; physical Android device and live Relay session not tested; Windows alpha installers have no Authenticode signature (verify SHA-256); Docker Compose/Caddy/HTTPS was not run in the development environment.", "!", badge("Important", "warn"))}
</div>''', "section-alt")
            body += section(f'''<div class="notice notice-info"><h3>Reporting a vulnerability</h3><p>Please do not open public issues for security problems. Use private GitHub Security Advisories in <a href="{APP}/security/advisories/new">fluxshell-app</a> and isolated test data only. Details: <a href="{APP}/blob/main/SECURITY.md">SECURITY.md</a>, <a href="{APP}/blob/main/docs/SECURITY-REPORT.md">SECURITY-REPORT.md</a>, <a href="{APP}/blob/main/docs/THREAT-MODEL.md">THREAT-MODEL.md</a>.</p></div>''')
        pages[f"security{sfx}.html"] = render(ru, f"security{sfx}.html", "Безопасность" if ru else "Security", "FluxShell security model, E2EE, updates and vulnerability reporting", body, active="Безопасность" if ru else "Security")
    return pages

CSS = r'''
:root{--bg:#090f14;--bg-2:#0d151d;--panel:#101a23;--panel-2:#0f1820;--border:#22352f;--border-2:#2b403b;--text:#e2e8f0;--muted:#94a3b8;--soft:#aab8c7;--accent:#34d399;--accent-2:#10b981;--ink:#07130e;--warn:#fbbf24;--warn-bg:#2a2110;--danger:#f87171;--radius:16px;--max:1180px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:radial-gradient(1100px 520px at 82% -12%,rgba(52,211,153,.13),transparent 62%),var(--bg);color:var(--text);font:16px/1.65 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;-webkit-text-size-adjust:100%}
a{color:inherit;text-decoration:none}a:focus-visible,button:focus-visible,summary:focus-visible{outline:2px solid var(--accent);outline-offset:4px}
img{max-width:100%;height:auto;display:block}
.wrap{max-width:var(--max);margin:0 auto;padding:0 24px}
code{font:0.88em/1.5 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:var(--accent);background:#0a141b;border:1px solid var(--border);border-radius:6px;padding:2px 6px;overflow-wrap:anywhere}
.hash code{display:inline-block;word-break:break-all;color:var(--soft)}
.site-header{position:sticky;top:0;z-index:20;background:rgba(9,15,20,.92);backdrop-filter:blur(12px);border-bottom:1px solid var(--border)}
.nav-wrap{min-height:72px;display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap;position:relative}
.brand{display:inline-flex;align-items:center;gap:9px;font-size:21px;font-weight:800;letter-spacing:-.02em}
.logo{color:var(--accent);font-family:ui-monospace,monospace}
.main-nav{display:flex;align-items:center;gap:18px;flex-wrap:wrap;color:var(--muted);font-size:14px}
.main-nav a{padding:6px 0;border-bottom:2px solid transparent;transition:color .15s,border-color .15s}
.main-nav a:hover{color:var(--text)}
.main-nav a.active{color:var(--accent);border-color:var(--accent);font-weight:600}
.lang-switch{color:var(--accent)!important;font-weight:700;border:1px solid #334155!important;border-radius:8px;padding:4px 10px!important}
.nav-toggle,.nav-burger{display:none}
.hero{padding:82px 0 54px;position:relative}
.eyebrow{font-size:12px;letter-spacing:2.4px;text-transform:uppercase;font-weight:800;color:var(--accent);margin:0 0 6px}
h1{font-size:clamp(38px,7vw,78px);line-height:1.04;letter-spacing:-.055em;margin:14px 0 20px;max-width:1000px}
h1 em{font-style:normal;color:var(--accent)}
h2{font-size:clamp(26px,4vw,42px);line-height:1.15;letter-spacing:-.035em;margin:8px 0 24px}
h3{font-size:18px;line-height:1.35;margin:0 0 8px;letter-spacing:-.01em}
.lead{max-width:760px;font-size:clamp(17px,2.1vw,20px);color:var(--soft);margin:0}
.lead-sm{max-width:820px;color:var(--soft);margin:0 0 18px}
.note,.meta{color:var(--muted);font-size:13px}
.section{padding:56px 0}.section-alt{background:linear-gradient(180deg,transparent,rgba(13,21,29,.65) 12%,rgba(13,21,29,.65) 88%,transparent)}
.subhead{margin:30px 0 14px;font-size:21px}
.btn-row{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}
.btn{display:inline-flex;align-items:center;justify-content:center;padding:12px 20px;border-radius:10px;font-weight:700;font-size:15px;line-height:1.25;transition:transform .12s,background .15s,border-color .15s;text-align:center}
.btn:hover{transform:translateY(-1px)}
.btn-primary{background:var(--accent);color:var(--ink)}
.btn-primary:hover{background:#5eead4}
.btn-secondary{border:1px solid #334155;color:var(--text);background:rgba(16,26,35,.5)}
.btn-secondary:hover{border-color:var(--accent);color:var(--accent)}
.btn-sm{padding:8px 13px;font-size:13.5px}
.badges{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
.badge{display:inline-block;font-size:11.5px;font-weight:700;letter-spacing:.4px;padding:3px 9px;border-radius:999px;border:1px solid var(--border-2);color:var(--soft);background:#0e1a21;white-space:nowrap}
.badge-alpha{color:#fbbf24;border-color:#5b4616;background:#241c0c}
.badge-ok{color:var(--accent);border-color:#225f4c;background:#0c2019}
.badge-neutral{color:var(--muted)}
.badge-warn{color:#fca5a5;border-color:#5f2424;background:#261010}
.grid{display:grid;gap:16px}.grid-2{grid-template-columns:repeat(2,minmax(0,1fr))}.grid-3{grid-template-columns:repeat(3,minmax(0,1fr))}
.card,.panel,.component-card,.download-card,.changelog-item{background:linear-gradient(180deg,#111c25,#0f1820);border:1px solid var(--border);border-radius:var(--radius);padding:22px}
.card p,.panel p,.component-card p,.download-card p,.changelog-item p{color:var(--soft);margin:0 0 8px}
.card p code,.panel p code,.download-card p code{color:var(--accent)}
.card-icon{font:700 20px ui-monospace,monospace;color:var(--accent);margin-bottom:10px}
.card-badge{position:relative;margin-bottom:6px}
.component-card{display:flex;flex-direction:column}.component-card .btn-row{margin-top:auto;padding-top:16px}
.cc-top,.dc-head,.ch-top{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.download-card{display:flex;flex-direction:column}.download-card .btn-row{margin-top:14px}
.download-card .hash{margin-top:10px}
.shots{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:10px}
.shots figure{margin:0;background:var(--panel);border:1px solid var(--border);border-radius:14px;overflow:hidden}
.shots img{width:100%;aspect-ratio:1320/820;object-fit:cover;border-bottom:1px solid var(--border)}
.shots figcaption{padding:10px 14px;color:var(--muted);font-size:13px}
.notice{border:1px solid var(--border);border-radius:14px;padding:20px 22px;background:var(--panel)}
.notice h3{margin-bottom:8px}.notice ul,.notice ol{margin:8px 0 0;padding-left:22px;color:var(--soft)}.notice li{margin:6px 0}
.notice-warn{border-color:#5b4616;background:linear-gradient(180deg,#1a150c,#120f0a)}
.notice-info{border-color:#1f5446;background:linear-gradient(180deg,#0d1b1a,#0c1518)}
.steps{margin:10px 0 0;padding-left:22px;color:var(--soft)}.steps li{margin:8px 0}
.link-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:10px}
.link-grid a{display:block;padding:13px 16px;border:1px solid var(--border);border-radius:10px;background:var(--panel);color:var(--accent);font-weight:600;font-size:14px;overflow-wrap:anywhere}
.link-grid a:hover{border-color:var(--accent)}
.faq-item{background:var(--panel);border:1px solid var(--border);border-radius:12px;padding:0;margin:0 0 10px}
.faq-item summary{cursor:pointer;padding:16px 20px;font-weight:650;font-size:16px;list-style-position:inside}
.faq-item p{padding:0 20px 16px;margin:0;color:var(--soft)}
.changelog-item{margin-bottom:12px}.changelog-item .meta{white-space:nowrap}
.text-link{color:var(--accent);font-weight:600}
.site-footer{border-top:1px solid var(--border);padding:34px 0 42px;color:var(--muted);margin-top:20px}
.footer-grid{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:28px}
.footer-grid p{margin:10px 0 0;max-width:480px;font-size:14px}
.footer-links{display:flex;flex-wrap:wrap;gap:10px 20px;align-content:start;justify-content:flex-end;font-size:14px}
.footer-links a:hover{color:var(--accent)}
@media(max-width:980px){.grid-3{grid-template-columns:repeat(2,minmax(0,1fr))}.main-nav{gap:14px;font-size:13.5px}}
@media(max-width:760px){
.wrap{padding:0 18px}.hero{padding:52px 0 36px}.section{padding:40px 0}
.grid-2,.grid-3,.shots,.footer-grid{grid-template-columns:1fr}
.nav-burger{display:block;font-size:24px;line-height:1;cursor:pointer;color:var(--text);padding:6px 8px;border:1px solid var(--border);border-radius:8px}
.main-nav{display:none;width:100%;flex-direction:column;align-items:flex-start;gap:4px;padding:8px 0 14px}
.nav-toggle:checked ~ .main-nav{display:flex}
.main-nav a{display:block;width:100%;padding:9px 4px;border-bottom:1px solid rgba(255,255,255,.05)}
.lang-switch{width:auto!important;margin-top:6px}
.footer-links{justify-content:flex-start}
.btn-row .btn{flex:1 1 auto}
h1{font-size:clamp(34px,10vw,54px)}
}
@media(max-width:430px){.wrap{padding:0 14px}.card,.panel,.component-card,.download-card{padding:18px}.btn{width:100%}.badges{gap:6px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.btn{transition:none}}
'''

def main():
    pages = build_pages()
    for name, content in pages.items():
        (ROOT / name).write_text(content, encoding="utf-8")
    (ROOT / "site.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    # sitemap
    urls = []
    for name in sorted(pages):
        priority = "1.0" if name in ("index.html", "en.html") else "0.8"
        urls.append(f'  <url><loc>{page_url(name)}</loc><changefreq>weekly</changefreq><priority>{priority}</priority></url>')
    for extra in ("packages.html", "packages-en.html", "privacy.html", "privacy-en.html"):
        urls.append(f'  <url><loc>{page_url(extra)}</loc><changefreq>monthly</changefreq><priority>0.4</priority></url>')
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n"
    (ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    print("GENERATED PAGES:", len(pages))

if __name__ == "__main__":
    main()
