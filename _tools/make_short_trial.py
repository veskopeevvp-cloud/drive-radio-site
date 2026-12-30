# TRIAL (2026-12-30), Bulgarian only: a short homepage + "Всички функции".
# Takes everything (styles, header, texts, footer) from the built Bulgarian page
# of the live site, so nothing is written twice. Run on branch short-home:
#   python3 _tools/make_short_images.py && python3 _tools/make_short_trial.py
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = subprocess.run(['git', 'show', 'main:index.html'], cwd=ROOT, capture_output=True, check=True).stdout.decode('utf-8')
# Bulgarian only: drop the hidden English copies
SRC = re.sub(r'<(span|li) data-l="en">.*?</\1>|<img data-l="en"[^>]*>', '', SRC, flags=re.S)
ALL = '/vsichki-funkcii/'


def once(html, old, new):
    if html.count(old) != 1:
        raise SystemExit('%d x %s' % (html.count(old), old[:70]))
    return html.replace(old, new)


def between(html, a, b):
    i = html.index(a)
    return html[i:html.index(b, i)]


PLAY = re.search(r'<a class="gplay" href="([^"]*bg\.driveradio\.app[^"]*)"', SRC).group(1)
PLAYER = re.search(r'<a class="btn btn-web" href="([^"]*)"', SRC).group(1)
VIDEO = re.search(r'data-yt="([^"]+)" aria-label="([^"]+)"', between(SRC, 'id="video"', '</section>'))
BANNER = between(SRC, '<!-- Christmas 2026 gift', '<main id="top">')
SRC = once(SRC, BANNER, '')
NAV = ('<a href="#radio">Drive Radio</a>', '<a href="#dashcam">Drive Dashcam</a>')

CSS = '''
  /* ---- short homepage ---- */
  .s-hero { padding-top: 40px; padding-bottom: 24px; text-align: center; }
  .s-hero .brand-name { font-size: 1.35rem; }
  .s-hero .lead { margin-inline: auto; max-width: 31em; }
  .s-hero .actions { justify-content: center; margin-top: 24px; }
  .device { margin: 36px auto 0; max-width: 980px; padding: 9px; border-radius: 40px; background: #17181b; border: 1px solid #34373c; box-shadow: 0 30px 90px rgba(255, 140, 26, 0.16); }
  .device img { width: 100%; height: auto; border-radius: 32px; }
  @media (max-width: 640px) { .device { padding: 5px; border-radius: 21px; margin-top: 28px; } .device img { border-radius: 16px; } .s-hero { padding-top: 28px; } }
  .s-list { display: grid; gap: 52px; grid-template-columns: 1fr; padding-top: 40px; padding-bottom: 64px; }
  .s-item h2 { font-size: clamp(1.4rem, 2.4vw, 1.7rem); }
  .s-item p { color: #c9ccd0; margin: 8px 0 0; }
  .s-item .how { display: inline-block; padding: 10px 0; font-weight: 600; text-decoration: none; }
  .s-item .how:hover { text-decoration: underline; }
  .s-pic { border-radius: var(--radius); overflow: hidden; border: 1px solid var(--line); margin-bottom: 18px; background: #000; }
  .s-pic img { width: 100%; height: auto; }
  .s-pic.car { aspect-ratio: 4 / 3; position: relative; }
  .s-pic.car .yt-facade img { height: 100%; object-position: 50% 45%; }
  .s-pic.car.on { aspect-ratio: 9 / 16; max-width: 340px; margin-inline: auto; }
  .s-pic.car iframe { width: 100%; height: 100%; border: 0; display: block; }
  .s-prem { display: inline-block; vertical-align: 0.25em; margin-left: 8px; font-size: 0.68rem; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; padding: 3px 9px; border-radius: 999px; background: rgba(255, 140, 26, 0.15); color: var(--orange); line-height: 1.4; }
  @media (min-width: 820px) {
    .s-list { grid-template-columns: repeat(6, 1fr); gap: 72px 28px; padding-top: 72px; padding-bottom: 88px; }
    .s-item { grid-column: span 2; }
    .s-item.wide { grid-column: 1 / -1; display: grid; grid-template-columns: 1.25fr 1fr; gap: 52px; align-items: center; }
    .s-item.wide .s-pic { margin: 0; }
    .s-item.wide.flip .s-pic { order: 2; }
    .s-item.wide.flip { grid-template-columns: 1fr 1.6fr; }
    .s-item.wide h2 { font-size: 2.1rem; }
  }
  .s-all { text-align: center; padding: 44px 0; }
  .s-all p { color: var(--dim); margin: 0 0 20px; }
  .s-two { display: grid; gap: 40px; grid-template-columns: 1fr; }
  @media (min-width: 820px) { .s-two { grid-template-columns: 1fr 1fr; gap: 40px; } }
  .s-two .s-item { grid-column: auto; }
  footer ul + h4 { margin-top: 24px; }
  .s-two .s-pic img { aspect-ratio: 1400 / 630; object-fit: cover; }
  /* ---- all functions ---- */
  .toc { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 26px; }
  .toc a { padding: 9px 15px; border-radius: 999px; border: 1px solid #33363b; color: var(--text); text-decoration: none; font-size: 0.93rem; }
  .toc a:hover { border-color: var(--orange); }
  .row, .web-band, #dashcam, #planove { scroll-margin-top: 24px; }
  .row-media.one-phone { max-width: 300px; justify-self: center; width: 100%; }
  .row-media.one-phone .shot { border-radius: 22px; }
</style>'''
base = once(SRC, '</style>', CSS)


def item(cls, pic, title, text, anchor, prem=False):
    return '''
    <article class="s-item %s">
      %s
      <div>
        <h2>%s%s</h2>
        <p>%s</p>
        <a class="how" href="%s#%s">Виж как работи →</a>
      </div>
    </article>''' % (cls, pic, title, ' <span class="s-prem">Premium</span>' if prem else '', text, ALL, anchor)


def pic(src, w, h, alt):
    return '<div class="s-pic"><img src="/img/%s" width="%d" height="%d" loading="lazy" alt="%s"></div>' % (src, w, h, alt)


car = '''<div class="s-pic car"><button type="button" class="yt-facade" data-yt="%s" aria-label="%s">
        <img src="/img/short-opel-bg.jpg" width="540" height="960" alt="">
        <span class="play"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg></span>
      </button></div>''' % VIDEO.groups()

gplay = '''<a class="gplay" href="%s"><img src="/img/gplay-bg.png" width="646" height="192" alt="Изтеглете от Google Play"></a>''' % PLAY

short = '''<main id="top">
  <div class="wrap s-hero" id="radio">
    <p class="brand-name">Drive <b>Radio</b></p>
    <h1>Без докосване. Само карай.</h1>
    <p class="lead">Качваш се в колата и любимото ти радио стартира автоматично.</p>
    <div class="actions">%s</div>
    <p class="note">Слушането е безплатно.</p>
    <div class="device"><img src="/img/new-cover.jpg" width="1800" height="810" alt="Drive Radio на телефона: часовник, температура, големи бутони и обложката на песента"></div>
  </div>

  <div class="wrap s-list">''' % gplay
short += item('wide', car, 'Стартира автоматично', 'Телефонът се свързва с колата по Bluetooth и радиото стартира. Дори да е заключен в джоба ти.', 'avtomatichen-start')
short += item('wide flip', pic('new-list.jpg', 1800, 810, 'Обложката на песента и любимите станции една до друга'), 'Голяма обложка', 'Виждаш коя песен звучи, а любимите ти станции са на едно докосване.', 'pesen')
short += item('', pic('new-alarm.jpg', 1200, 900, 'Будилникът звъни в 15:31 с Viva Rock, бутони Още 10 минути и Стоп'), 'Будилник с радио', 'Събуждаш се с любимата си станция.', 'budilnik', True)
short += item('', pic('new-widgets.jpg', 1200, 900, 'Трите размера на уиджета за началния екран'), 'Уиджети', 'Радиото е на началния екран, в три размера.', 'uidzheti', True)
short += item('', pic('new-android-auto.jpg', 1200, 900, 'Drive Radio в Android Auto на екрана на колата, до навигацията'), 'Android Auto', 'На екрана на колата, до навигацията.', 'android-auto')
short += '''
  </div>

  <section class="divider s-all">
    <div class="wrap">
      <p>Има още: добавяне на станции от цял свят, запис на пътя, еквалайзер, таймер за сън.</p>
      <a class="btn btn-ghost" href="%s">Всички функции</a>
    </div>
  </section>

  <section class="divider">
    <div class="wrap s-two">
      <article class="s-item">
        <div class="s-pic"><img src="/img/web-player-bg.webp" width="1400" height="630" loading="lazy" alt="Уеб плеърът на Drive Radio в браузъра"></div>
        <h2>Слушай и вкъщи</h2>
        <p>На компютъра, телевизора и iPhone, направо в браузъра.</p>
        <a class="how" href="%s">Отвори уеб плеъра →</a>
      </article>
      <article class="s-item" id="dashcam">
        <div class="s-pic"><img src="/img/dashcam-winter.jpg" width="1600" height="720" loading="lazy" alt="Drive Dashcam записва пътя със скорост, час и място"></div>
        <h2><span class="brand-inline">Drive <b>Dashcam</b></span></h2>
        <p>Другото ни приложение: видеорегистратор, който стартира автоматично.</p>
        <a class="how" href="%s#dashcam">Виж Drive Dashcam →</a>
      </article>
    </div>
  </section>
</main>
''' % (ALL, PLAYER, ALL)

main_old = between(base, '<main id="top">', '<footer>')
home = once(base, main_old, short + '\n')
home = once(home, NAV[0], '<a href="%s">Всички функции</a>' % ALL)
home = once(home, NAV[1], '<a href="%s#dashcam">Drive Dashcam</a>' % ALL)
# The video opens upright: widen the frame to the portrait format when it plays
home = once(home, "b.replaceWith(f);", "var c = b.closest('.car'); if (c) c.classList.add('on');\n      b.replaceWith(f);")
(ROOT / 'index.html').write_text(home, encoding='utf-8')

# ---- Всички функции: the same explanations as today, new pictures, 3 new rows ----
full = main_old
full = once(full, between(full, '<!-- APP PICKER -->', '<!-- /APP PICKER -->'),
            '<a class="to-top" id="to-top" href="#top"><span aria-hidden="true">↑</span><span class="sr">Нагоре</span></a>\n')
hero = between(full, '<div class="wrap hero" id="radio">', '<section class="divider" id="video"')
toc = [('avtomatichen-start', 'Автоматичен старт'), ('stancii', 'Добавяне на станции'), ('pesen', 'Песен и обложка'),
       ('kola', 'Екран за колата'), ('android-auto', 'Android Auto'), ('budilnik', 'Будилник'), ('uidzheti', 'Уиджети'),
       ('zapis', 'Запис на пътя'), ('web', 'Уеб плеър'), ('planove', 'Безплатно и Premium'), ('dashcam', 'Drive Dashcam')]
full = once(full, hero, '''<div class="wrap" id="radio" style="padding-top:48px;padding-bottom:48px">
    <p class="brand-name">Drive <b>Radio</b></p>
    <h1>Всички функции</h1>
    <p class="lead">Избери какво те интересува.</p>
    <div class="toc">%s</div>
  </div>

  ''' % ''.join('<a href="#%s">%s</a>' % t for t in toc))
for n, anchor in ((1, 'avtomatichen-start'), (2, 'stancii'), (3, 'pesen'), (4, 'kola'), (5, 'zapis')):
    full, c = re.subn(r'(<!-- Row %d:[^\n]*-->\s*<div class="row[^"]*")' % n, r'\1 id="%s"' % anchor, full, count=1)
    assert c == 1, n
full = once(full, '<div class="web-band">', '<div class="web-band" id="web">')
full, c = re.subn(r'<section class="divider">(\s*<div class="wrap">\s*<h2>\s*<span data-l="bg">Безплатно и Premium)', r'<section class="divider" id="planove">\1', full)
assert c == 1


def swap(html, old, new, w, h):
    return once(re.sub(r'<img [^>]*src="/img/%s"[^>]*>' % re.escape(old), '@@', html), '@@',
                '<img src="/img/%s" width="%d" height="%d" loading="lazy" alt="Drive Radio с новия облик">' % (new, w, h))


full = swap(full, 'radio-winter-playing.jpg', 'new-cover.jpg', 1800, 810)
full = swap(full, 'phone-player.jpg', 'new-portrait.jpg', 700, 1556)
full = swap(full, 'radio-carmode-buttons.jpg', 'new-list.jpg', 1800, 810)
aa = re.search(r'\n          <div>\s*<div class="shot"><img src="/img/android-auto-ford\.jpg".*?</p>\s*</div>', full, re.S).group(0)
full = once(full, aa, '')
full = once(full, '<li><span data-l="bg">Работи с Android Auto</span></li>', '<li><span data-l="bg">Голямата обложка се показва и на легнал, и на изправен телефон</span></li>')


def row(anchor, flip, k, title, text, ticks, media):
    return '''
      <div class="row%s" id="%s">
        <div class="row-text">
          <span class="k">%s</span>
          <h3>%s</h3>
          <p>%s</p>
          <ul class="ticks">%s</ul>
        </div>
        %s
      </div>
''' % (' flip' if flip else '', anchor, k, title, text, ''.join('<li>%s</li>' % t for t in ticks), media)


new = row('android-auto', False, 'ANDROID AUTO', 'На екрана на колата',
          'Ако колата ти има Android Auto, Drive Radio е на нейния екран, до навигацията. Виждаш песента и обложката и сменяш станциите от екрана или от волана.',
          ['Безплатно', 'Любимите станции са и на екрана на колата'],
          '<div class="row-media"><div class="shot"><img src="/img/android-auto-ford.jpg" width="1600" height="970" loading="lazy" alt="Drive Radio в Android Auto до Waze"></div></div>')
new += row('budilnik', True, 'БУДИЛНИК · PREMIUM', 'Събуждаш се с любимата си станция',
           'Избираш час, дни и станция и сутринта те буди радиото, като звукът се усилва плавно. Ако няма интернет, звъни мелодията на телефона.',
           ['Няколко будилника: за всеки ден или еднократно', '„Още 10 минути“ с едно докосване', 'Имаш еднократен будилник? Приложението предлага да прескочи обичайния'],
           '<div class="row-media one-phone"><div class="shot"><img src="/img/new-alarm-phone.jpg" width="700" height="1556" loading="lazy" alt="Будилникът звъни: час, станция и бутони Още 10 минути и Стоп"></div></div>')
new += row('uidzheti', False, 'УИДЖЕТИ · PREMIUM', 'Радиото на началния екран',
           'Пускаш, спираш и сменяш станцията от началния екран, без да отваряш приложението.',
           ['Три размера и пет скина', 'Любимите станции са направо в уиджета', 'Виждаш песента и обложката'],
           '<div class="row-media"><div class="shot"><img src="/img/new-widgets.jpg" width="1200" height="900" loading="lazy" alt="Трите размера на уиджета"></div></div>')
full = once(full, '<!-- Row 5: trip recording', new + '\n      <!-- Row 5: trip')
# after three added rows the sides alternate again
full = once(full, '<div class="row" id="zapis"', '<div class="row flip" id="zapis"')
full = once(full, '<li><span data-l="bg">Собствени настройки на еквалайзера</span></li>',
            '<li><span data-l="bg">Собствени настройки на еквалайзера</span></li>\n            <li>Будилник с радио</li>\n            <li>Уиджети за началния екран</li>')
page = once(base, main_old, full)
page = once(page, NAV[0], '<a href="/">Начало</a>')
page = page.replace('<a class="mark" href="#top">', '<a class="mark" href="/">')
page = re.sub(r'<title>.*?</title>', '<title>Всички функции на Drive Radio и Drive Dashcam</title>', page)
page = once(page, '<link rel="canonical" href="https://driveradio.app/">', '<link rel="canonical" href="https://driveradio.app%s">' % ALL)
page = re.sub(r'<link rel="alternate" hreflang[^>]*>\n', '', page)
out = ROOT / ALL.strip('/') / 'index.html'
out.parent.mkdir(exist_ok=True)
out.write_text(page, encoding='utf-8')
print('home', len(home) // 1024, 'KB; all', len(page) // 1024, 'KB')
