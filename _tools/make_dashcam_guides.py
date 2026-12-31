"""Drive Dashcam guide pages (BG + EN), 2026-12-06.

Text approved by Vesko and fact-checked by the Drive Video session against the
live Play listing (drive_video/store/play_listing.md). Claims stay within it:
no Android Auto/CarPlay, no iOS, no parking mode, no cloud, no "evidence for
insurers"; the "Tap to start recording" note stays. Wording: "стартира
автоматично", never "сам/само"/"тръгва"; "докосваш", never "пипаш".

BG/EN only, so the language menu offers just those two.

python -I _tools/make_dashcam_guides.py   (run from the site root)
"""
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://driveradio.app'
DASHPLAY = 'https://play.google.com/store/apps/details?id=bg.driveradio.drive_dashcam'

PAGES = {
    'auto': {'bg': '/videoregistrator-v-telefona/', 'en': '/en/dash-cam-app-starts-automatically/'},
    'gps': {'bg': '/videoregistrator-s-gps/', 'en': '/en/dash-cam-app-with-gps/'},
}
RADIO_GUIDE = {'bg': ('/radio-v-kolata/', 'Как радиото да стартира автоматично в колата'),
               'en': ('/en/radio-starts-automatically-in-car/', 'How to make the radio start automatically in your car')}

UI = {
    'bg': {'home': '/', 'back': '← Drive Dashcam', 'dash': '/drive-dashcam/', 'by': 'Веско от', 'more': 'Още полезно',
           'privacy': 'Поверителност', 'badge': '/img/gplay-bg.png', 'bw': 646, 'bh': 192,
           'badge_alt': 'Изтеглете Drive Dashcam от Google Play',
           'cta': 'Пробвай в колата си. Записът е безплатен.', 'lang_name': 'Български', 'flag': 'bg'},
    'en': {'home': '/en/', 'back': '← Drive Dashcam', 'dash': '/en/drive-dashcam/', 'by': 'Vesko from', 'more': 'More guides',
           'privacy': 'Privacy', 'badge': '/img/gplay-en.png', 'bw': 564, 'bh': 168,
           'badge_alt': 'Get Drive Dashcam on Google Play',
           'cta': 'Try it in your car. Recording is free.', 'lang_name': 'English', 'flag': 'gb'},
}


def fig(name, lang, alt, caption, phone=False):
    w, h = (600, 1200) if phone else (1600, 800)
    cls = ' class="phone"' if phone else ''
    return (f'<figure{cls}>\n  <div class="shot"><img src="/img/{name}-{lang}.jpg" width="{w}" height="{h}" '
            f'alt="{html.escape(alt)}" loading="lazy"></div>\n  <figcaption>{caption}</figcaption>\n</figure>')


def body_auto_bg():
    L = 'bg'
    return f"""<p>Видеорегистраторът помага само ако записва точно в момента, в който се случи нещо. А телефонът ти вече има добра камера, GPS и датчик за удар. Липсваше едно: да не трябва да се сещаш да пуснеш записа.</p>
<p>Затова направихме Drive Dashcam. Ето как работи.</p>
<h2>Качваш се и записът стартира автоматично</h2>
<p>Избираш колата веднъж. После, щом телефонът се свърже с колата по Bluetooth, записът стартира автоматично. Когато слезеш и връзката прекъсне, приложението изчаква 5, 15 или 30 секунди – ти избираш колко – и спира записа. Така кратко прекъсване на Bluetooth по пътя не спира записа.</p>
{fig('dc-car', L, 'Drive Dashcam: избор на колата по Bluetooth', 'Избираш колата веднъж. Останалото става при свързване.', phone=True)}
<h2>Какво има във видеото</h2>
<ul>
  <li>Дата, час, скорост, GPS позиция и адрес – записани директно в картината.</li>
  <li>Записът е на кратки части, така че при внезапно изключване се губи възможно най-малко.</li>
  <li>Когато мястото свърши, най-старите клипове се изтриват автоматично. Ти избираш колко място да заемат (безплатно до 8 GB).</li>
  <li>Телефонът може да е хоризонтално или вертикално – клиповете излизат изправени.</li>
  <li>Бърза снимка по време на запис и бутон за изключване на микрофона.</li>
</ul>
{fig('dc-recording', L, 'Запис с Drive Dashcam: скорост, час, координати и адрес върху видеото', 'Скорост, час и адрес върху самото видео.')}
<h2>При удар клипът остава</h2>
<p>Телефонът има датчик за удар (G-сензор). При силен удар Drive Dashcam заключва автоматично текущия и предишния клип и те не се изтриват. Така остава и това, което е довело до удара, а не само самият момент. Има и бутон, с който защитаваш момента на ръка.</p>
<h2>Записва и докато ползваш навигация</h2>
<p>Отваряш навигацията или музиката и записът продължава – в малък прозорец или като малък брояч „REC“ над другите приложения. Когато колата стои дълго на едно място, записът минава в пауза и продължава автоматично, щом потеглиш.</p>
{fig('dc-over-nav', L, 'Drive Dashcam записва, докато навигацията е на екрана', 'Навигацията на екрана, а записът продължава.')}
<h2>Добре е да знаеш</h2>
<ul>
  <li>Android не позволява на приложенията да включват камерата напълно автоматично. Затова при свързване понякога ще видиш известие „Докосни, за да започне записът“. В „Помощ“ в приложението има стъпки как да стартира автоматично на твоя телефон.</li>
  <li>Записът натоварва телефона, особено на слънце. Drive Dashcam следи дали телефонът се затопля и намалява качеството, ако е нужно, а при критична температура спира безопасно и пази последния клип. При дълъг път дръж телефона на зарядно и далеч от пряко слънце.</li>
  <li>Закрепи телефона здраво. Спазвай местните закони за запис и за ползване на телефон по време на шофиране.</li>
</ul>
<h2>Безплатно ли е?</h2>
<p>Да. Записът, защитата при удар и картата на пътуванията са безплатни, без реклами и без профил. Видеото остава на телефона ти – нищо не се качва никъде.</p>
<p>С Premium (7 дни безплатно) получаваш още: повече от една кола, автоматично отваряне на музиката (например Drive Radio) и навигацията, дневник на пробега с износ за Excel, изрязване на важните секунди и 16 или 32 GB за записи.</p>
<p>Ако нещо не работи при теб, пиши ми на <a href="mailto:info.driveradio@gmail.com">info.driveradio@gmail.com</a>.</p>"""


def body_gps_bg():
    L = 'bg'
    return f"""<p>Когато нещо се случи на пътя, първият въпрос е „къде точно беше и с колко карах?“. Ровенето в двайсет клипа с еднакви имена не помага. Затова в Drive Dashcam записите са подредени по пътувания и всяко пътуване е на картата.</p>
<h2>Докосваш пътя и клипът стартира оттам</h2>
<p>Маршрутът се вижда на картата, оцветен по скорост. Докосваш място от пътя и клипът стартира точно от тази секунда във вградения плейър. Не търсиш кой файл е, нито превърташ.</p>
{fig('dc-map', L, 'Карта на пътуване в Drive Dashcam, оцветена по скорост', 'Маршрутът, оцветен по скорост. Докосваш място и клипът стартира оттам.', phone=True)}
<h2>Всяко пътуване поотделно</h2>
<p>Клиповете са събрани по пътувания – с разстояние, средна и максимална скорост. Веднага виждаш кое пътуване ти трябва.</p>
{fig('dc-trips', L, 'Списък с пътувания в Drive Dashcam: разстояние, средна и максимална скорост', 'Пътуванията с разстояние и скорости.', phone=True)}
<h2>Скоростта и мястото са върху самото видео</h2>
<p>Дата, час, скорост, GPS координати и адрес се записват директно в картината. Така се виждат и когато пуснеш клипа на друг телефон или компютър. Адресът се намира чрез услуга на Google и го изключваш с едно докосване, ако не го искаш.</p>
{fig('dc-recording', L, 'Видео от Drive Dashcam със скорост, координати и улица', 'Скорост, координати и улица в ъгъла на видеото.')}
<h2>Цялото пътуване като едно видео</h2>
<p>Пускаш пътуването и то върви като едно видео, клип след клип. Споделяш клип или го запазваш в галерията с едно докосване.</p>
{fig('dc-player', L, 'Вграденият плейър на Drive Dashcam', 'Вграденият плейър.', phone=True)}
<h2>За тези, които искат повече (Premium)</h2>
<ul>
  <li>Графика на скоростта по маршрута.</li>
  <li>Маршрут за Google Earth и Strava (GPX).</li>
  <li>Дневник на пробега с износ за Excel.</li>
  <li>Свой надпис върху видеото, например номера на колата.</li>
</ul>
<h2>Остава при теб</h2>
<p>Видеото, маршрутите и настройките остават на телефона ти. Нищо не се качва никъде, а клип излиза от приложението само когато ти го споделиш или запазиш. Записът и картата са безплатни, без реклами и без профил.</p>
<p>Спазвай местните закони за запис и за ползване на телефон по време на шофиране.</p>"""


def body_auto_en():
    L = 'en'
    return f"""<p>A dash cam only helps if it is recording at the moment something happens. Your phone already has a good camera, GPS and an impact sensor. One thing was missing: not having to remember to start it.</p>
<p>So we built Drive Dashcam. Here is how it works.</p>
<h2>Get in and recording starts automatically</h2>
<p>Pick your car once. From then on, as soon as your phone connects to the car over Bluetooth, recording starts automatically. When you get out and the connection drops, the app waits 5, 15 or 30 seconds – your choice – and then stops. So a short Bluetooth drop on the road won't stop the recording.</p>
{fig('dc-car', L, 'Drive Dashcam: picking the car over Bluetooth', 'Pick your car once. The rest happens when you connect.', phone=True)}
<h2>What's in the video</h2>
<ul>
  <li>Date, time, speed, GPS position and street address, burned into the picture.</li>
  <li>Recording in short parts, so a sudden shutdown loses as little as possible.</li>
  <li>When space runs out, the oldest clips are deleted automatically. You choose how much space they use (up to 8 GB free).</li>
  <li>Landscape or upright mount – clips come out upright either way.</li>
  <li>Quick photo while recording and a microphone on/off button.</li>
</ul>
{fig('dc-recording', L, 'Recording with Drive Dashcam: speed, time, coordinates and address on the video', 'Speed, time and address on the video itself.')}
<h2>On impact, the clip stays</h2>
<p>Your phone has an impact sensor (G-sensor). On a hard impact Drive Dashcam automatically locks the current and the previous clip, so they are not deleted. You keep what led up to it, not just the moment itself. There is also a button to protect a moment by hand.</p>
<h2>It keeps recording while you navigate</h2>
<p>Open navigation or music and recording carries on – in a small window or as a small "REC" counter over other apps. When the car stands still for a long time, recording pauses and resumes automatically when you drive off.</p>
{fig('dc-over-nav', L, 'Drive Dashcam keeps recording while navigation is on screen', 'Navigation on screen, recording carries on.')}
<h2>Good to know</h2>
<ul>
  <li>Android does not let apps switch the camera on fully automatically, so when you connect you may sometimes see a "Tap to start recording" notification. Help in the app shows how to make it start automatically on your phone.</li>
  <li>Recording is hard work for a phone, especially in the sun. Drive Dashcam watches whether the phone is heating up, lowers the quality if needed, and at a critical temperature stops safely and keeps the last clip. On long trips keep the phone charging and out of direct sunlight.</li>
  <li>Mount the phone firmly. Follow local laws on recording and on using a phone while driving.</li>
</ul>
<h2>Is it free?</h2>
<p>Yes. Recording, impact protection and the trip map are free, with no ads and no account. Your video stays on your phone – nothing is uploaded.</p>
<p>Premium (7 days free) adds more than one car, opening your music (for example Drive Radio) and navigation automatically, a mileage log with Excel export, cutting just the seconds that matter, and 16 or 32 GB of recording space.</p>
<p>If something doesn't work for you, write to me at <a href="mailto:info.driveradio@gmail.com">info.driveradio@gmail.com</a>.</p>"""


def body_gps_en():
    L = 'en'
    return f"""<p>When something happens on the road, the first question is "where exactly was it, and how fast was I going?". Digging through twenty clips with similar names doesn't help. That's why Drive Dashcam groups recordings into trips and puts every trip on the map.</p>
<h2>Tap the road and the clip starts there</h2>
<p>The route is on the map, coloured by speed. Tap a spot on the road and the clip starts at that very second in the built-in player. No hunting for the right file, no scrubbing.</p>
{fig('dc-map', L, 'A Drive Dashcam trip on the map, coloured by speed', 'The route coloured by speed. Tap a spot and the clip starts there.', phone=True)}
<h2>Every trip on its own</h2>
<p>Clips are grouped into trips, with distance, average and top speed, so you see at once which trip you need.</p>
{fig('dc-trips', L, 'Drive Dashcam trip list with distance, average and top speed', 'Trips with distance and speeds.', phone=True)}
<h2>Speed and place on the video itself</h2>
<p>Date, time, speed, GPS coordinates and street address are burned into the picture, so they show even when you play the clip on another phone or a computer. The address is looked up through a Google service, and you can switch it off with one tap.</p>
{fig('dc-recording', L, 'Drive Dashcam video with speed, coordinates and street', 'Speed, coordinates and street in the corner of the video.')}
<h2>A whole trip as one video</h2>
<p>Play a trip and it runs as one video, clip after clip. Share a clip or save it to your gallery with one tap.</p>
{fig('dc-player', L, 'The Drive Dashcam built-in player', 'The built-in player.', phone=True)}
<h2>For those who want more (Premium)</h2>
<ul>
  <li>Speed graph along the route.</li>
  <li>Route for Google Earth and Strava (GPX).</li>
  <li>Mileage log with Excel export.</li>
  <li>Your own text on the video, such as your number plate.</li>
</ul>
<h2>It stays with you</h2>
<p>Your video, routes and settings stay on your phone. Nothing is uploaded, and a clip leaves the app only when you share or save it. Recording and the map are free, with no ads and no account.</p>
<p>Follow local laws on recording and on using a phone while driving.</p>"""


CONTENT = {
    ('auto', 'bg'): ('Видеорегистратор в телефона: приложение, което стартира автоматично',
                     'Drive Dashcam превръща телефона във видеорегистратор, който стартира автоматично, щом телефонът се свърже с колата по Bluetooth. При удар клипът се заключва. Как работи и как се настройва.',
                     body_auto_bg, 'guide_dashcam_bg'),
    ('gps', 'bg'): ('Видеорегистратор с GPS: всяко пътуване на картата, със скоростта върху видеото',
                    'Drive Dashcam записва скорост, час, GPS позиция и адрес директно във видеото, а всяко пътуване е на картата, оцветено по скорост. Докосваш място от пътя и клипът стартира точно оттам.',
                    body_gps_bg, 'guide_dashcam_gps_bg'),
    ('auto', 'en'): ('Dash cam app for Android that starts automatically',
                     'Drive Dashcam turns your phone into a dash cam that starts recording automatically when the phone connects to your car over Bluetooth. On impact the clip is locked. How it works and how to set it up.',
                     body_auto_en, 'guide_dashcam_en'),
    ('gps', 'en'): ('Dash cam app with GPS: every trip on the map, with your speed on the video',
                    'Drive Dashcam burns speed, time, GPS position and street address into the video, and puts every trip on a map coloured by speed. Tap a spot on the road and the clip starts right there.',
                    body_gps_en, 'guide_dashcam_gps_en'),
}

TITLES_SHORT = {
    ('auto', 'bg'): 'Видеорегистратор в телефона, който стартира автоматично',
    ('gps', 'bg'): 'Видеорегистратор с GPS: всяко пътуване на картата',
    ('auto', 'en'): 'Dash cam app for Android that starts automatically',
    ('gps', 'en'): 'Dash cam app with GPS: every trip on the map',
}


def page(key, lang):
    title, desc, body, campaign = CONTENT[(key, lang)]
    ui = UI[lang]
    url = SITE + PAGES[key][lang]
    other = 'gps' if key == 'auto' else 'auto'
    alts = '\n'.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{PAGES[key][l]}">' for l in ('bg', 'en'))
    menu = '\n'.join(
        f'        <li><a href="{PAGES[key][l]}" hreflang="{l}" lang="{l}" data-lang="{l}"'
        f'{" aria-current=\"true\"" if l == lang else ""}><img class="flag" src="/img/flag-{UI[l]["flag"]}.svg" width="18" height="12" alt="">{UI[l]["lang_name"]}</a></li>'
        for l in ('bg', 'en'))
    play = (f'{DASHPLAY}&amp;referrer=utm_source%3Ddriveradio.app%26utm_medium%3Dwebsite%26utm_campaign%3D{campaign}')
    t, d = html.escape(title), html.escape(desc)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t} | Drive Dashcam</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
{alts}
<link rel="alternate" hreflang="x-default" href="{SITE}{PAGES[key]['en']}">
<link rel="icon" href="/img/icon.png">
<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Drive Studio">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{SITE}/img/dc-recording-{lang}.jpg">
<meta property="og:image:width" content="1600">
<meta property="og:image:height" content="800">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap">
<link rel="stylesheet" href="/assets/guide.css?v=5">
</head>
<body>
<header>
  <div class="wrap bar">
    <a class="mark" href="{ui['home']}">Drive <b>Studio</b></a>
    <details class="lang-menu">
      <summary aria-label="Language: {ui['lang_name']}"><img class="flag" src="/img/flag-{ui['flag']}.svg" width="18" height="12" alt=""><span>{ui['lang_name']}</span><svg class="caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></summary>
      <ul>
{menu}
      </ul>
    </details>
  </div>
</header>
<main>
  <article>
    <p class="crumb"><a href="{ui['dash']}">{ui['back']}</a></p>
    <h1>{t}</h1>
    <p class="byline">{ui['by']} <span class="brand">Drive <b>Dashcam</b></span></p>

{body()}

    <div class="cta">
      <p>{ui['cta']}</p>
      <div class="row">
        <a class="gplay" href="{play}"><img src="{ui['badge']}" width="{ui['bw']}" height="{ui['bh']}" alt="{ui['badge_alt']}"></a>
      </div>
    </div>
  </article>
  <nav class="more" aria-label="{ui['more']}">
    <h3>{ui['more']}</h3>
    <ul>
      <li><a href="{PAGES[other][lang]}">{TITLES_SHORT[(other, lang)]}</a></li>
      <li><a href="{RADIO_GUIDE[lang][0]}">{RADIO_GUIDE[lang][1]}</a></li>
    </ul>
  </nav>
  <p class="back"><a href="{ui['dash']}">{ui['back']}</a></p>
</main>
<footer>
  <div class="wrap">
    <a class="mark" href="{ui['home']}">Drive <b>Studio</b></a>
    <a href="mailto:info.driveradio@gmail.com">info.driveradio@gmail.com</a>
    <span class="social" style="display:inline-flex;flex-wrap:wrap;align-items:center;gap:0 6px"><span>{'Последвай ни' if lang == 'bg' else 'Follow us'}</span><a href="https://www.facebook.com/share/16ciFQAFHEw/" target="_blank" rel="noopener me" aria-label="Facebook" title="Facebook" style="display:inline-flex;padding:11px"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M22 12a10 10 0 1 0-11.56 9.88v-6.99H7.9V12h2.54V9.8c0-2.5 1.49-3.89 3.77-3.89 1.09 0 2.24.2 2.24.2v2.46h-1.26c-1.24 0-1.63.77-1.63 1.56V12h2.78l-.44 2.89h-2.34v6.99A10 10 0 0 0 22 12z"/></svg></a><a href="https://www.instagram.com/driveradio.app" target="_blank" rel="noopener me" aria-label="Instagram" title="Instagram" style="display:inline-flex;padding:11px"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" d="M7.5 3h9A4.5 4.5 0 0 1 21 7.5v9a4.5 4.5 0 0 1-4.5 4.5h-9A4.5 4.5 0 0 1 3 16.5v-9A4.5 4.5 0 0 1 7.5 3zM12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8z"/><circle cx="17.2" cy="6.8" r="1.2"/></svg></a><a href="https://www.tiktok.com/@drive.radio" target="_blank" rel="noopener me" aria-label="TikTok" title="TikTok" style="display:inline-flex;padding:11px"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg></a><a href="https://www.youtube.com/@driveradioapp" target="_blank" rel="noopener me" aria-label="YouTube" title="YouTube" style="display:inline-flex;padding:11px"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M5 4.5h14A4 4 0 0 1 23 8.500v7a4 4 0 0 1-4 4H5a4 4 0 0 1-4-4v-7a4 4 0 0 1 4-4zm4.800 4v7l6-3.500z"/></svg></a></span>
    <a href="https://player.driveradio.app/dashcam/privacy-policy.html">{ui['privacy']}</a>
    <span>© 2026 Drive Studio</span>
  </div>
</footer>
<script>
  // Close the language menu on a click outside it or on Escape.
  (function () {{
    var menu = document.querySelector('.lang-menu');
    if (!menu) return;
    document.addEventListener('click', function (e) {{ if (!menu.contains(e.target)) menu.open = false; }});
    document.addEventListener('keydown', function (e) {{ if (e.key === 'Escape') menu.open = false; }});
  }})();
  // Remember the language chosen here, so the home page opens in it too.
  document.querySelectorAll('[data-lang]').forEach(function (a) {{
    a.addEventListener('click', function () {{
      try {{ localStorage.setItem('driveStudioLang', a.getAttribute('data-lang')); }} catch (e) {{}}
    }});
  }});
  try {{ localStorage.setItem('driveStudioLang', '{lang}'); }} catch (e) {{}}
</script>
</body>
</html>
"""


BANNED = ('стартира само', 'стартира сам', 'тръгва', 'пипаш', 'пипне', 'Android Auto', 'CarPlay', 'iPhone')

for (key, lang) in CONTENT:
    out = page(key, lang)
    for w in BANNED:
        assert w not in out, (key, lang, w)
    path = os.path.join(ROOT, PAGES[key][lang].strip('/').replace('/', os.sep), 'index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(out)
    print('wrote', PAGES[key][lang])
