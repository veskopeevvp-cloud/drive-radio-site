# Builds every language version of the homepage from one source.
#
#   _tools/home.src.html  ->  index.html     (Bulgarian, https://driveradio.app/)
#                         ->  en/index.html  (English,   https://driveradio.app/en/)
#                         ->  el/ it/ ro/ sr/ tr/ ru/ uk/index.html   (2026-11-30)
#
# home.src.html carries every text in Bulgarian and English (<span data-l="bg"> /
# <span data-l="en">); the CSS shows the one matching <html lang>. The other
# seven languages are the languages the app itself speaks: their pages are the
# English page with the texts replaced from _tools/i18n/<lang>.json (see
# i18n_common.py). The hidden Drive Dashcam section is left out of them.
# Each URL has ONE fixed language, so Google sees a separate page per language.
#
# Edit home.src.html (and the json files when an English text changes), then run:
#   python _tools/make_home.py
# A changed English text without a translation stops the build and names it.
# (Folders starting with "_" are not published by GitHub Pages / Jekyll.)
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / '_tools'))
from i18n_common import strip_for_bg_en, strip_for_extra_lang, translate

SRC = (ROOT / '_tools' / 'home.src.html').read_text(encoding='utf-8')
SITE = 'https://driveradio.app'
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


def url_of(code):
    return SITE + '/' if code == 'bg' else SITE + '/' + code + '/'


def path_of(code):
    return '/' if code == 'bg' else '/' + code + '/'


HREFLANG = '\n'.join(
    ['<link rel="alternate" hreflang="%s" href="%s">' % (code, url_of(code)) for code, _ in LANGS]
    + ['<link rel="alternate" hreflang="x-default" href="%s">' % url_of('en')])

CARET = ('<svg class="caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">'
         '<path d="M6 9l6 6 6-6"/></svg>')


def lang_menu(current):
    name = dict(LANGS)[current]
    items = '\n'.join(
        '          <li><a href="%s" hreflang="%s" lang="%s"%s>%s%s</a></li>'
        % (path_of(code), code, code, ' aria-current="true"' if code == current else '', flag(code), label)
        for code, label in LANGS)
    return ('      <details class="lang-menu">\n'
            '        <summary aria-label="Language: %s">%s<span>%s</span>%s</summary>\n'
            '        <ul>\n%s\n        </ul>\n'
            '      </details>') % (name, flag(current), name, CARET, items)


PAGES = {
    'bg': {
        'out': ROOT / 'index.html',
        'LANG': 'bg',
        'TITLE': 'Drive Radio – онлайн радио, което стартира автоматично в колата',
        'DESCRIPTION': 'С Drive Radio твоето онлайн радио стартира автоматично, щом телефонът се свърже с колата по Bluetooth. Работи и при заключен телефон, с Android Auto и бутоните на волана. Слушането е безплатно.',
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
        'out': ROOT / 'en' / 'index.html',
        'LANG': 'en',
        'TITLE': 'Drive Radio – online radio that starts by itself in your car',
        'DESCRIPTION': 'With Drive Radio your online radio starts by itself when the phone connects to the car over Bluetooth. Works with the phone locked, with Android Auto and the steering wheel buttons. Listening is free.',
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
TRANSLATIONS = {}
for code in EXTRA:
    strings = json.loads((ROOT / '_tools' / 'i18n' / (code + '.json')).read_text(encoding='utf-8'))
    meta = strings.pop('_meta')
    TRANSLATIONS[code] = strings
    page = dict(PAGES['en'])
    page.update({k: v for k, v in meta.items() if k != 'NAME'})
    page['out'] = ROOT / code / 'index.html'
    page['LANG'] = 'sr-Latn' if code == 'sr' else code
    # The web player speaks all 9 languages since 2026-11-30.
    page['PLAYER'] = 'https://player.driveradio.app/?lang=' + code
    PAGES[code] = page

for key, page in PAGES.items():
    page['URL'] = url_of(key)
    page['PLAY'] = play('home_' + key)
    page['DASHPLAY'] = play('home_' + key, DASHPLAY)
    page['HREFLANG'] = HREFLANG
    page['LANG_MENU'] = lang_menu(key)
    page['VIDEO_HIDDEN'] = '' if page['VIDEO_ID'] else 'hidden'
    page['TOUR_HIDDEN'] = '' if page['TOUR_ID'] else 'hidden'
    html = SRC
    for name, value in page.items():
        if name == 'out':
            continue
        html = html.replace('{{' + name + '}}', value)
    if '{{' in html:
        raise SystemExit('unfilled placeholder in ' + key)
    if key in TRANSLATIONS:
        html = translate(strip_for_extra_lang(html), TRANSLATIONS[key], key)
    else:
        html = strip_for_bg_en(html)
    page['out'].parent.mkdir(parents=True, exist_ok=True)
    page['out'].write_text(html, encoding='utf-8', newline='\n')
    print('wrote', page['out'].relative_to(ROOT))

# sitemap.xml: regenerate the homepage entries (guides are left as they are).
sitemap_path = ROOT / 'sitemap.xml'
sitemap = sitemap_path.read_text(encoding='utf-8')
home_locs = {url_of(code) for code, _ in LANGS}
blocks = re.findall(r'  <url>\n.*?</url>\n', sitemap, re.S)
lastmod = {}
for b in blocks:
    loc = re.search(r'<loc>(.*?)</loc>', b).group(1)
    if loc in home_locs:
        sitemap = sitemap.replace(b, '')
        lastmod[loc] = re.search(r'<lastmod>(.*?)</lastmod>', b).group(1)
alternates = ''.join('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>\n' % (code, url_of(code)) for code, _ in LANGS)
alternates += '    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>\n' % url_of('en')
TODAY = '2026-11-30'
home_blocks = ''.join(
    '  <url>\n    <loc>%s</loc><lastmod>%s</lastmod>\n%s  </url>\n' % (url_of(code), TODAY, alternates)
    for code, _ in LANGS)
head = re.search(r'<urlset[^>]*>\n', sitemap)
sitemap = sitemap[:head.end()] + home_blocks + sitemap[head.end():]
sitemap_path.write_text(sitemap, encoding='utf-8', newline='\n')
print('updated sitemap.xml homepage entries')
