# Builds the homepage and the "All features" page in all 21 languages (2026-12-30).
#
#   _tools/home.src.html      ->  index.html, en/index.html, de/ fr/ es/ ...
#   _tools/pages.src.html     ->  one short page per feature
#   _tools/features.src.html  ->  vsichki-funkcii/ (Bulgarian), <lang>/features/ (the others)
#   shared: site.css, footer.part.html, scripts.part.html
#
# The sources carry every text in Bulgarian and English:
#   <span data-l="bg">..</span><span data-l="en">..</span>   and   alt="[[bg||en]]"
# Every built page holds ONE language only. The other 19 are the English page
# with the texts replaced from _tools/i18n/<lang>.json (key = the English text).
# The two Drive Dashcam guides exist in BG and EN only.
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
LANGS = [('bg', 'Български'), ('en', 'English'), ('de', 'Deutsch'), ('fr', 'Français'), ('es', 'Español'),
         ('it', 'Italiano'), ('pt', 'Português'), ('nl', 'Nederlands'), ('pl', 'Polski'), ('cs', 'Čeština'),
         ('sk', 'Slovenčina'), ('hu', 'Magyar'), ('sl', 'Slovenščina'), ('hr', 'Hrvatski'), ('sr', 'Srpski'),
         ('mk', 'Македонски'), ('ro', 'Română'), ('el', 'Ελληνικά'), ('tr', 'Türkçe'), ('ru', 'Русский'), ('uk', 'Українська')]
EXTRA = [code for code, _ in LANGS if code not in ('bg', 'en')]
# Flag shown next to each language (img/flag-*.svg)
FLAG = {code: code for code, _ in LANGS}
FLAG.update(en='gb', cs='cz', sl='si', sr='rs', el='gr', uk='ua')


def flag(code):
    return '<img class="flag" src="/img/flag-%s.svg" width="18" height="12" alt="">' % FLAG[code]



def home_path(code):
    return '/' if code == 'bg' else '/' + code + '/'


def features_path(code):
    return '/vsichki-funkcii/' if code == 'bg' else '/' + code + '/features/'


# One page per feature: pages.src.html
FEATURE = {}
for pid, bg, slug, tb, te, db, de, body in re.findall(
        r'<!-- PAGE (\S+) \| (\S+) \| (\S+)\nTITLE (.*?) \|\| (.*?)\nDESC (.*?) \|\| (.*?) -->\n(.*?)\n<!-- /PAGE -->',
        (T / 'pages.src.html').read_text(encoding='utf-8'), re.S):
    FEATURE[pid] = {'bg': bg, 'slug': slug, 'title': (tb, te), 'desc': (db, de), 'body': body}
# Languages where a longer guide already is the page of this feature
NINE = ('bg', 'en', 'el', 'it', 'ro', 'sr', 'tr', 'ru', 'uk')
GUIDE = {'auto-start': NINE, 'android-auto': NINE, 'alarm': ('bg', 'en')}
# What to show at the end of each page
NEXT = {'stations': ('song', 'web', 'auto-start'), 'song': ('stations', 'widgets', 'alarm'), 'car-screen': ('auto-start', 'recording', 'android-auto'),
        'widgets': ('alarm', 'song', 'stations'), 'recording': ('car-screen', 'auto-start', 'android-auto'), 'web': ('stations', 'song', 'widgets'),
        'plans': ('alarm', 'widgets', 'recording'), 'faq': ('auto-start', 'android-auto', 'stations'), 'dashcam': (),
        'auto-start': ('android-auto', 'car-screen', 'song'), 'android-auto': ('auto-start', 'car-screen', 'song'), 'alarm': ('widgets', 'song', 'stations')}


def page_path(pid):
    return lambda code: FEATURE[pid]['bg'] if code == 'bg' else '/%s/%s/' % (code, FEATURE[pid]['slug'])


CARET = ('<svg class="caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">'
         '<path d="M6 9l6 6 6-6"/></svg>')


def lang_menu(current, path, langs):
    name = dict(LANGS)[current]
    items = '\n'.join(
        '          <li><a href="%s" hreflang="%s" lang="%s"%s>%s%s</a></li>'
        % (path(code), code, code, ' aria-current="true"' if code == current else '', flag(code), label)
        for code, label in langs)
    return ('      <details class="lang-menu">\n'
            '        <summary aria-label="Language: %s">%s<span>%s</span>%s</summary>\n'
            '        <ul>\n%s\n        </ul>\n'
            '      </details>') % (name, flag(current), name, CARET, items)


def hreflang(path, langs):
    return '\n'.join(
        ['<link rel="alternate" hreflang="%s" href="%s">' % (code, SITE + path(code)) for code, _ in langs]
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
      <!-- DASH --><a href="{{P:dashcam}}">Drive Dashcam</a><!-- /DASH -->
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
    # The web player speaks all 21 languages (2026-12-30).
    PAGES[code]['PLAYER'] = 'https://player.driveradio.app/?lang=' + code


def jsonld(kind, code, page, path):
    app = {
        '@type': 'MobileApplication', '@id': SITE + '/#app', 'name': 'Drive Radio', 'operatingSystem': 'Android',
        'applicationCategory': 'MultimediaApplication', 'inLanguage': page['LANG'],
        'description': page['DESCRIPTION'], 'url': SITE + home_path(code), 'installUrl': PLAY,
        'image': SITE + '/img/icon.png', 'screenshot': SITE + '/img/new-hero.jpg',
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'},
        'publisher': {'@type': 'Organization', 'name': 'Drive Studio', 'url': SITE + '/', 'email': 'info.driveradio@gmail.com',
                      'sameAs': ['https://www.facebook.com/share/16ciFQAFHEw/', 'https://www.instagram.com/driveradio.app', 'https://www.tiktok.com/@drive.radio', 'https://www.youtube.com/@driveradioapp']},
    }
    if kind == 'home':
        # WebSite = the name Google may show above our results
        graph = [{'@type': 'WebSite', 'name': 'Drive Radio', 'alternateName': ['DriveRadio', 'driveradio.app'], 'url': SITE + '/'}, app]
    else:
        crumbs = [('Drive Radio', home_path(code))]
        if kind != 'features':
            crumbs.append((page['F_TITLE'], features_path(code)))
        crumbs.append((page['TITLE'], path(code)))
        graph = [{'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(crumbs)]}]
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=1)


def picture_text(before, english):
    """An untranslated picture text becomes the title it stands under, in the page's language."""
    if 'Google Play' in english:
        return 'Google Play'
    titles = re.findall(r'<h[1-3][^>]*>(.*?)</h[1-3]>', before, re.S)
    return ' '.join(re.sub(r'<[^>]+>', ' ', titles[-1]).split()).replace('"', '&quot;') if titles else 'Drive Radio'


def one_language(html, code):
    """Leaves only the texts of this language."""
    if code in EXTRA:
        # the Dashcam guides and the small English labels over the titles are BG/EN only
        html = re.sub(r'\s*<p class="dash-guides">.*?</p>', '', html, flags=re.S)
        html = re.sub(r'\s*<li data-l="en"><a href="/en/dash-cam-app[^>]*>.*?</a></li>', '', html)
        html = re.sub(r'\s*<span class="k">[A-Z ]+</span>', '', html)
    html = re.sub(r'<!-- /?G_ALARM -->', '', html)
    html = html.replace('<!-- DASH -->', '').replace('<!-- /DASH -->', '')
    if code != 'en':  # picture texts written only in English: marked here, see picture_text
        html = re.sub(r'(<img[^>]*? alt=")(?=[A-Z])([^"]*")', lambda m: m.group(0) if re.search('[а-я]', m.group(2)) else m.group(1) + '@@' + m.group(2), html)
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
    html = re.sub(r'\[\[((?:(?!\]\]).)*?)\|\|(.*?)\]\]',
                  lambda m: m.group(1) if code == 'bg' else text(m.group(2)).replace('"', '&quot;'), html)
    html = re.sub(r'\s*<li></li>', '', html)  # a link this language does not have
    html = html.replace('<img data-l="%s" ' % mine, '<img ')
    if missing:
        raise SystemExit('%s: %d untranslated, first: %s' % (code, len(missing), missing[0][:80]))
    assert 'data-l=' not in html
    html = re.sub(r'alt="@@([^"]*)"', lambda m: 'alt="%s"' % picture_text(html[:m.start()], m.group(1)), html)
    return re.sub(r'\n[ \t]*(?=\n[ \t]*\n)', '', html)


def read(name):
    return (T / name).read_text(encoding='utf-8')


CARDS = dict((re.search(r'P:([a-z-]+)', c).group(1), c) for c in re.findall(r'<a class="f-card".*?</a>', read('features.src.html'), re.S))


def feature_source(pid):
    more = ''
    if NEXT[pid]:
        more = """
  <section class="more">
    <div class="wrap">
      <h2><span data-l="bg">Виж още</span><span data-l="en">See also</span></h2>
      <div class="f-grid">
      %s
      </div>
    </div>
  </section>
""" % '\n      '.join(CARDS[n] for n in NEXT[pid])
    get = '' if pid == 'dashcam' else """
    <div class="get">
      <a class="gplay" href="{{PLAY}}"><img data-l="bg" src="/img/gplay-bg.png" width="646" height="192" alt="Изтеглете от Google Play"><img data-l="en" src="/img/gplay-en.png" width="564" height="168" alt="Get it on Google Play"></a>
      <p><span data-l="bg">Безплатно приложение за Android без реклами.</span><span data-l="en">Free Android app without ads.</span></p>
    </div>"""
    return """<main id="top">
  <div class="wrap page">
    <p class="crumb"><a href="{{FEATURES}}">← <span data-l="bg">Всички функции</span><span data-l="en">All features</span></a></p>
    %s%s
  </div>
%s  <div class="wrap">
    <p class="back"><a class="btn btn-ghost" href="{{FEATURES}}">← <span data-l="bg">Всички функции</span><span data-l="en">All features</span></a></p>
  </div>
</main>

""" % (FEATURE[pid]['body'], get, more)


KINDS = [('home', home_path, read('home.src.html')), ('features', features_path, read('features.src.html'))]
KINDS += [(pid, page_path(pid), feature_source(pid)) for pid in FEATURE]
CODES = [c for c, _ in LANGS]


def codes_of(kind):
    """Languages for which this builder makes the page (guides are made elsewhere)."""
    return [c for c in CODES if c not in GUIDE.get(kind, ())]


for kind, path, main in KINDS:
    source = HEAD + main + read('footer.part.html') + '\n' + read('scripts.part.html') + '\n</body>\n</html>\n'
    for code in codes_of(kind):
        if sys.argv[1:] and code not in sys.argv[1:]:
            continue
        page = PAGES[code]
        v = dict(page)
        if kind == 'features':
            v.update(TITLE=page['F_TITLE'], DESCRIPTION=page['F_DESCRIPTION'])
        elif kind != 'home':
            t, d = FEATURE[kind]['title'], FEATURE[kind]['desc']
            v.update(TITLE='[[%s||%s]]' % t, DESCRIPTION='[[%s||%s]]' % d)
        if kind != 'home':
            v.update(OG_TITLE=v['TITLE'], OG_DESCRIPTION=v['DESCRIPTION'])
        menu = LANGS
        v.update(NAV=NAV['home' if kind == 'home' else 'features'], CSS=read('site.css'), JSONLD=jsonld(kind, code, v, path),
                 HREFLANG=hreflang(path, menu), URL=SITE + path(code), LANG_MENU=lang_menu(code, path, menu),
                 HOME=home_path(code), FEATURES=features_path(code),
                 PLAY=play(kind + '_' + code), DASHPLAY=play(kind + '_' + code, DASHPLAY),
                 VIDEO_HIDDEN='' if page['VIDEO_ID'] else 'hidden', TOUR_HIDDEN='' if page['TOUR_ID'] else 'hidden')
        html = source
        for _ in range(2):  # NAV holds placeholders itself
            for name, value in v.items():
                html = html.replace('{{' + name + '}}', value)
            html = re.sub(r'\{\{P:([a-z-]+)\}\}', lambda m: page_path(m.group(1))(code), html)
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
made = [(path, codes_of(kind)) for kind, path, _ in KINDS]
mine = {SITE + p(c) for p, codes in made for c in codes}
for block in re.findall(r'  <url>\n.*?</url>\n', sitemap, re.S):
    if re.search(r'<loc>(.*?)</loc>', block).group(1) in mine:
        sitemap = sitemap.replace(block, '')
blocks = ''
for p, codes in made:
    alt = ''.join('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>\n' % (c, SITE + p(c)) for c in codes)
    if 'en' in codes:
        alt += '    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>\n' % (SITE + p('en'))
    for c in codes:
        blocks += '  <url>\n    <loc>%s</loc><lastmod>%s</lastmod>\n%s  </url>\n' % (SITE + p(c), TODAY, alt)
head = re.search(r'<urlset[^>]*>\n', sitemap)
sitemap = sitemap[:head.end()] + blocks + sitemap[head.end():]
sitemap_path.write_text(sitemap, encoding='utf-8')
print('updated sitemap.xml')
