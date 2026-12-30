# Builds the homepage and the "All features" page in all 9 languages (2026-12-30).
#
#   _tools/home.src.html      ->  index.html, en/index.html, el/ it/ ro/ sr/ tr/ ru/ uk/
#   _tools/features.src.html  ->  vsichki-funkcii/ (Bulgarian), <lang>/features/ (the others)
#   shared: site.css, footer.part.html, scripts.part.html
#
# The sources carry every text in Bulgarian and English:
#   <span data-l="bg">..</span><span data-l="en">..</span>   and   alt="[[bg||en]]"
# Every built page holds ONE language only. The other seven are the English page
# with the texts replaced from _tools/i18n/<lang>.json (key = the English text).
# <!-- DASH --> blocks, the Drive Dashcam section and its footer are BG/EN only
# until the Dashcam texts are translated.
#
# Edit the sources (and the json files when an English text changes), then run:
#   python3 _tools/make_home.py          (all languages)
#   python3 _tools/make_home.py bg en    (only these, while the texts are still changing)
# A changed English text without a translation stops the build and names it.
# (Folders starting with "_" are not published by GitHub Pages / Jekyll.)
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
T = ROOT / '_tools'
SITE = 'https://driveradio.app'
TODAY = '2026-12-30'  # last real change of these pages, goes into sitemap.xml
PLAY = 'https://play.google.com/store/apps/details?id=bg.driveradio.app'
DASHPLAY = 'https://play.google.com/store/apps/details?id=bg.driveradio.drive_dashcam'


def play(campaign, base=PLAY):
    return base + '&amp;referrer=utm_source%3Ddriveradio.app%26utm_medium%3Dwebsite%26utm_campaign%3D' + campaign


# Menu order: Bulgarian and English first, then the app's other languages.
LANGS = [('bg', 'Български'), ('en', 'English'), ('el', 'Ελληνικά'), ('it', 'Italiano'),
         ('ro', 'Română'), ('sr', 'Srpski'), ('tr', 'Türkçe'), ('ru', 'Русский'), ('uk', 'Українська')]
EXTRA = [code for code, _ in LANGS if code not in ('bg', 'en')]
# Flag shown next to each language (img/flag-*.svg)
FLAG = {'bg': 'bg', 'en': 'gb', 'el': 'gr', 'it': 'it', 'ro': 'ro', 'sr': 'rs', 'tr': 'tr', 'ru': 'ru', 'uk': 'ua'}


def flag(code):
    return '<img class="flag" src="/img/flag-%s.svg" width="18" height="12" alt="">' % FLAG[code]



def home_path(code):
    return '/' if code == 'bg' else '/' + code + '/'


def features_path(code):
    return '/vsichki-funkcii/' if code == 'bg' else '/' + code + '/features/'


def guide_path(code, bg, slug):
    return bg if code == 'bg' else '/%s/%s/' % (code, slug)


CARET = ('<svg class="caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">'
         '<path d="M6 9l6 6 6-6"/></svg>')


def lang_menu(current, path):
    name = dict(LANGS)[current]
    items = '\n'.join(
        '          <li><a href="%s" hreflang="%s" lang="%s"%s>%s%s</a></li>'
        % (path(code), code, code, ' aria-current="true"' if code == current else '', flag(code), label)
        for code, label in LANGS)
    return ('      <details class="lang-menu">\n'
            '        <summary aria-label="Language: %s">%s<span>%s</span>%s</summary>\n'
            '        <ul>\n%s\n        </ul>\n'
            '      </details>') % (name, flag(current), name, CARET, items)


def hreflang(path):
    return '\n'.join(
        ['<link rel="alternate" hreflang="%s" href="%s">' % (code, SITE + path(code)) for code, _ in LANGS]
        + ['<link rel="alternate" hreflang="x-default" href="%s">' % (SITE + path('en'))])


HEAD = '''<!doctype html>
<html lang="{{LANG}}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITLE}}</title>
<meta name="description" content="{{DESCRIPTION}}">
<link rel="canonical" href="{{URL}}">
{{HREFLANG}}
<script type="application/ld+json">
{{JSONLD}}
</script>
<link rel="icon" href="/img/icon.png">
<!-- Link previews (Viber, Messenger, Facebook...): our icon, not a random screenshot -->
<meta property="og:type" content="website">
<meta property="og:locale" content="{{OG_LOCALE}}">
<meta property="og:url" content="{{URL}}">
<meta property="og:site_name" content="Drive Studio">
<meta property="og:title" content="{{OG_TITLE}}">
<meta property="og:description" content="{{OG_DESCRIPTION}}">
<meta property="og:image" content="https://driveradio.app/img/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Drive Radio">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;800&display=swap">
<style>
{{CSS}}</style>
</head>
<body>

<header>
  <div class="wrap bar">
    <a class="mark" href="{{HOME}}">Drive <b>Studio</b></a>
    <nav aria-label="Main">
      {{NAV}}
      <!-- DASH --><a href="{{FEATURES}}#dashcam">Drive Dashcam</a><!-- /DASH -->
{{LANG_MENU}}
    </nav>
  </div>
</header>

'''
NAV = {
    'home': '<a href="{{FEATURES}}"><span data-l="bg">Всички функции</span><span data-l="en">All features</span></a>',
    'features': '<a href="{{HOME}}"><span data-l="bg">Начало</span><span data-l="en">Home</span></a>',
}

PAGES = {
    'bg': {
        'LANG': 'bg',
        'TITLE': 'Drive Radio – онлайн радио за кола, стартира автоматично',
        'DESCRIPTION': 'Безплатно приложение за радио в колата. Любимата ти станция стартира автоматично по Bluetooth или с Android Auto, и при заключен телефон. Без реклами в приложението.',
        'F_TITLE': 'Всички функции на Drive Radio: радио в колата, будилник, Android Auto',
        'F_DESCRIPTION': 'Всичко, което Drive Radio прави: автоматичен старт по Bluetooth, онлайн радио с Android Auto, будилник с радио, уиджети, песен и обложка, запис на пътя.',
        'OG_LOCALE': 'bg_BG',
        'OG_TITLE': 'Drive Radio – Без докосване. Само карай.',
        'OG_DESCRIPTION': 'Качваш се, телефонът се свързва с колата и твоето радио стартира автоматично.',
        'PLAYER': 'https://player.driveradio.app/?lang=bg',
        # Real-car Short (YouTube): empty VIDEO_ID hides the section on that page
        # 2026-11-28: Opel Insignia Short replaced the Citroen one (-r-MTbUttYo, short-car-bg.jpg)
        'VIDEO_ID': 'R5jfosoET8A',
        'VIDEO_URL': 'https://youtube.com/shorts/R5jfosoET8A',
        'VIDEO_POSTER': '/img/short-opel-bg.jpg',
        'VIDEO_LABEL': 'Пусни видеото: Drive Radio в истинска кола',
        # App tour Short (2026-11-27); empty TOUR_ID hides that section
        'TOUR_ID': 'HaLtzakHkxw',
        'TOUR_URL': 'https://youtube.com/shorts/HaLtzakHkxw',
        'TOUR_POSTER': '/img/short-tour-bg.jpg',
        'TOUR_LABEL': 'Пусни видеото: обиколка на Drive Radio',
        # iPhone + Apple Watch Short (2026-12-02), in the web player section
        'IPHONE_ID': 'coDoIw8Sb1k',
        'IPHONE_POSTER': '/img/iphone-watch-bg.webp',
        'IPHONE_LABEL': 'Пусни видеото: Drive Radio на iPhone + Apple Watch',
    },
    'en': {
        'LANG': 'en',
        'TITLE': 'Drive Radio – car radio app that starts automatically',
        'DESCRIPTION': 'Free internet radio app for your car. Your favorite station plays automatically when the phone connects to Bluetooth, or in Android Auto. No ads in the app.',
        'F_TITLE': 'Drive Radio features: car radio app with alarm, widgets, Android Auto',
        'F_DESCRIPTION': 'Everything Drive Radio does: automatic start over Bluetooth, online radio with Android Auto, a radio alarm, home screen widgets, song and cover, road recording.',
        'OG_LOCALE': 'en_US',
        'OG_TITLE': 'Drive Radio – No tapping. Just drive.',
        'OG_DESCRIPTION': 'Get in, your phone connects to the car and your radio starts by itself.',
        'PLAYER': 'https://player.driveradio.app/?lang=en',
        # 2026-11-28: Opel Insignia Short replaced the Citroen one (qOX-3EwZtns, short-car-en.jpg)
        'VIDEO_ID': 'EGB0Udueyl4',
        'VIDEO_URL': 'https://youtube.com/shorts/EGB0Udueyl4',
        'VIDEO_POSTER': '/img/short-opel-en.jpg',
        'VIDEO_LABEL': 'Play the video: Drive Radio in a real car',
        'TOUR_ID': 'LFHNiWHaVFo',
        'TOUR_URL': 'https://youtube.com/shorts/LFHNiWHaVFo',
        'TOUR_POSTER': '/img/short-tour-en.jpg',
        'TOUR_LABEL': 'Play the video: a tour of Drive Radio',
        'IPHONE_ID': '4NLhzy4KKBc',
        'IPHONE_POSTER': '/img/iphone-watch-en.webp',
        'IPHONE_LABEL': 'Play the video: Drive Radio on iPhone + Apple Watch',
    },
}

# The extra languages reuse the English page (English videos, screenshots and
# Play badge) and open the web player in their own language.
STRINGS = {}
for code in EXTRA:
    strings = json.loads((T / 'i18n' / (code + '.json')).read_text(encoding='utf-8'))
    meta = strings.pop('_meta')
    STRINGS[code] = strings
    PAGES[code] = dict(PAGES['en'], **{k: v for k, v in meta.items() if k != 'NAME'})
    PAGES[code]['LANG'] = 'sr-Latn' if code == 'sr' else code
    PAGES[code]['PLAYER'] = 'https://player.driveradio.app/?lang=' + code


def jsonld(kind, code, page):
    app = {
        '@type': 'MobileApplication', '@id': SITE + '/#app', 'name': 'Drive Radio', 'operatingSystem': 'Android',
        'applicationCategory': 'MultimediaApplication', 'inLanguage': page['LANG'],
        'description': page['DESCRIPTION'], 'url': SITE + home_path(code), 'installUrl': PLAY,
        'image': SITE + '/img/icon.png', 'screenshot': SITE + '/img/new-hero.jpg',
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'},
        'publisher': {'@type': 'Organization', 'name': 'Drive Studio', 'url': SITE + '/', 'email': 'info.driveradio@gmail.com'},
    }
    if kind == 'home':
        # WebSite = the name Google may show above our results
        graph = [{'@type': 'WebSite', 'name': 'Drive Radio', 'alternateName': ['DriveRadio', 'driveradio.app'], 'url': SITE + '/'}, app]
    else:
        graph = [{'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Drive Radio', 'item': SITE + home_path(code)},
            {'@type': 'ListItem', 'position': 2, 'name': page['F_TITLE'], 'item': SITE + features_path(code)}]}]
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=1)


def one_language(html, code):
    """Leaves only the texts of this language."""
    if code in EXTRA:
        html = re.sub(r'<!-- DASH -->.*?<!-- /DASH -->', '', html, flags=re.S)
        html, a = re.subn(r'\s*<h4 lang="en" class="brand-inline dash-foot">.*?</h4>\s*<ul class="dash-foot">.*?</ul>', '', html, flags=re.S)
        assert a == 1
        html = re.sub(r'\s*<!-- =+ DRIVE DASHCAM =+ -->.*?</section>\n', '\n', html, flags=re.S)
    if code in EXTRA:  # the alarm guide is BG/EN only
        html = re.sub(r'<!-- G_ALARM -->.*?<!-- /G_ALARM -->', '', html, flags=re.S)
    html = re.sub(r'<!-- /?G_ALARM -->', '', html)
    html = html.replace('<!-- DASH -->', '').replace('<!-- /DASH -->', '')
    mine, other = ('bg', 'en') if code == 'bg' else ('en', 'bg')
    html = re.sub(r'<(span|li) data-l="%s">.*?</\1>|<img data-l="%s"[^>]*>' % (other, other), '', html, flags=re.S)
    missing = []

    def text(key):
        if code not in EXTRA:
            return key
        if key not in STRINGS[code]:
            missing.append(key)
        return STRINGS[code].get(key, key)

    html = re.sub(r'<(span|li) data-l="%s">(.*?)</\1>' % mine,
                  lambda m: '<li>' + text(m.group(2)) + '</li>' if m.group(1) == 'li' else text(m.group(2)), html, flags=re.S)
    html = re.sub(r'\[\[(.*?)\|\|(.*?)\]\]',
                  lambda m: m.group(1) if code == 'bg' else text(m.group(2)).replace('"', '&quot;'), html)
    html = html.replace('<img data-l="%s" ' % mine, '<img ')
    if missing:
        raise SystemExit('%s: %d untranslated, first: %s' % (code, len(missing), missing[0][:80]))
    assert 'data-l=' not in html
    return re.sub(r'\n[ \t]*(?=\n[ \t]*\n)', '', html)


def read(name):
    return (T / name).read_text(encoding='utf-8')


for kind, path in (('home', home_path), ('features', features_path)):
    source = HEAD + read(kind + '.src.html') + read('footer.part.html') + '\n' + read('scripts.part.html') + '\n</body>\n</html>\n'
    for code, page in PAGES.items():
        if sys.argv[1:] and code not in sys.argv[1:]:
            continue
        v = dict(page)
        v.update(NAV=NAV[kind], CSS=read('site.css'), JSONLD=jsonld(kind, code, page), HREFLANG=hreflang(path),
                 URL=SITE + path(code), LANG_MENU=lang_menu(code, path), HOME=home_path(code), FEATURES=features_path(code),
                 PLAY=play(kind + '_' + code), DASHPLAY=play(kind + '_' + code, DASHPLAY),
                 G_AUTO=guide_path(code, '/radio-v-kolata/', 'radio-starts-automatically-in-car'),
                 G_AA=guide_path(code, '/android-auto-radio/', 'internet-radio-android-auto'),
                 G_ALARM='/budilnik-s-radio/' if code == 'bg' else '/en/radio-alarm-clock-app/',
                 VIDEO_HIDDEN='' if page['VIDEO_ID'] else 'hidden', TOUR_HIDDEN='' if page['TOUR_ID'] else 'hidden')
        if kind == 'features':
            v.update(TITLE=page['F_TITLE'], DESCRIPTION=page['F_DESCRIPTION'], OG_TITLE=page['F_TITLE'], OG_DESCRIPTION=page['F_DESCRIPTION'])
        html = source
        for _ in range(2):  # NAV holds placeholders itself
            for name, value in v.items():
                html = html.replace('{{' + name + '}}', value)
        if '{{' in html:
            raise SystemExit('unfilled placeholder in %s: %s' % (code, re.search(r'\{\{.{0,30}', html).group(0)))
        html = one_language(html, code)
        out = ROOT / path(code).strip('/') / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding='utf-8')
        print('wrote', out.relative_to(ROOT), len(html) // 1024, 'KB')

# sitemap.xml: regenerate the entries of these pages (the guides stay as they are)
sitemap_path = ROOT / 'sitemap.xml'
sitemap = sitemap_path.read_text(encoding='utf-8')
mine = {SITE + p(code) for p in (home_path, features_path) for code, _ in LANGS}
for block in re.findall(r'  <url>\n.*?</url>\n', sitemap, re.S):
    if re.search(r'<loc>(.*?)</loc>', block).group(1) in mine:
        sitemap = sitemap.replace(block, '')
blocks = ''
for p in (home_path, features_path):
    alt = ''.join('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>\n' % (c, SITE + p(c)) for c, _ in LANGS)
    alt += '    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>\n' % (SITE + p('en'))
    for c, _ in LANGS:
        blocks += '  <url>\n    <loc>%s</loc><lastmod>%s</lastmod>\n%s  </url>\n' % (SITE + p(c), TODAY, alt)
head = re.search(r'<urlset[^>]*>\n', sitemap)
sitemap = sitemap[:head.end()] + blocks + sitemap[head.end():]
sitemap_path.write_text(sitemap, encoding='utf-8')
print('updated sitemap.xml')
