# Builds the two universal guides in the app's 7 other languages (2026-11-30):
#
#   en/radio-starts-automatically-in-car/  ->  <lang>/radio-starts-automatically-in-car/
#   en/internet-radio-android-auto/        ->  <lang>/internet-radio-android-auto/
#   for lang in el it ro sr tr ru uk
#
# The English page is the template: every English text listed in
# _tools/i18n/guides/_keys.json is replaced by the entry at the same position
# in _tools/i18n/guides/<lang>.json; links, campaign tags and the language menu
# are rewritten for the language. It also gives the BG and EN versions of these
# two guides the 9-language menu and full hreflang, and regenerates their
# sitemap entries. (The Bulgarian-radio guide stays BG + EN only.)
#
# Edit the English guide (and the json files when its text changes), then run:
#   python _tools/make_guides_i18n.py
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://driveradio.app'
I18N = ROOT / '_tools' / 'i18n' / 'guides'
TODAY = '2026-12-30'

LANGS = [('bg', 'Български'), ('en', 'English'), ('de', 'Deutsch'), ('fr', 'Français'), ('es', 'Español'),
         ('it', 'Italiano'), ('pt', 'Português'), ('nl', 'Nederlands'), ('pl', 'Polski'), ('cs', 'Čeština'),
         ('sk', 'Slovenčina'), ('hu', 'Magyar'), ('sl', 'Slovenščina'), ('hr', 'Hrvatski'), ('sr', 'Srpski'),
         ('mk', 'Македонски'), ('ro', 'Română'), ('el', 'Ελληνικά'), ('tr', 'Türkçe'), ('ru', 'Русский'), ('uk', 'Українська')]
EXTRA = ['el', 'it', 'ro', 'sr', 'tr', 'ru', 'uk']
FLAG = {code: code for code, _ in LANGS}
FLAG.update(en='gb', cs='cz', sl='si', sr='rs', el='gr', uk='ua')

GUIDES = [
    {'slug': 'radio-starts-automatically-in-car', 'bg': '/radio-v-kolata/', 'campaign': 'guide_autostart'},
    {'slug': 'internet-radio-android-auto', 'bg': '/android-auto-radio/', 'campaign': 'guide_android_auto'},
]

CARET = ('<svg class="caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">'
         '<path d="M6 9l6 6 6-6"/></svg>')
MENU_JS = ("  // Close the language menu on a click outside it or on Escape.\n"
           "  (function () {\n"
           "    var menu = document.querySelector('.lang-menu');\n"
           "    if (!menu) return;\n"
           "    document.addEventListener('click', function (e) { if (!menu.contains(e.target)) menu.open = false; });\n"
           "    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') menu.open = false; });\n"
           "  })();\n")


def path_of(guide, code):
    if code == 'bg':
        return guide['bg']
    return '/%s/%s/' % (code, guide['slug'])


def hreflang(guide):
    lines = ['<link rel="alternate" hreflang="%s" href="%s%s">' % (c, SITE, path_of(guide, c)) for c, _ in LANGS]
    lines.append('<link rel="alternate" hreflang="x-default" href="%s%s">' % (SITE, path_of(guide, 'en')))
    return '\n'.join(lines) + '\n'


def flag(code):
    return '<img class="flag" src="/img/flag-%s.svg" width="18" height="12" alt="">' % FLAG[code]


def lang_menu(guide, current):
    name = dict(LANGS)[current]
    items = '\n'.join(
        '        <li><a href="%s" hreflang="%s" lang="%s" data-lang="%s"%s>%s%s</a></li>'
        % (path_of(guide, c), c, c, c, ' aria-current="true"' if c == current else '', flag(c), label)
        for c, label in LANGS)
    return ('    <details class="lang-menu">\n'
            '      <summary aria-label="Language: %s">%s<span>%s</span>%s</summary>\n'
            '      <ul>\n%s\n      </ul>\n'
            '    </details>') % (name, flag(current), name, CARET, items)


ALTERNATES = re.compile(r'<link rel="alternate" hreflang=[^>]*>\n')
LANG_NAV = re.compile(r'    <nav class="lang" aria-label="Language">.*?</nav>|    <details class="lang-menu">.*?</details>', re.S)


def with_menu_and_hreflang(html, guide, code):
    html = ALTERNATES.sub('', html)
    html = re.sub(r'(<link rel="canonical" href="[^"]*">\n)', lambda m: m.group(1) + hreflang(guide), html, count=1)
    html, n = LANG_NAV.subn(lang_menu(guide, code), html, count=1)
    assert n == 1, 'language nav not found'
    html = html.replace('/assets/guide.css?v=4"', '/assets/guide.css?v=5"')
    if MENU_JS not in html:
        html = html.replace('<script>\n', '<script>\n' + MENU_JS, 1)
    return html


keys = json.loads((I18N / '_keys.json').read_text(encoding='utf-8'))
order = sorted(range(len(keys)), key=lambda i: -len(keys[i]))   # longest first

# The radio alarm guide is written in BG and EN; the other 19 languages have the
# short page from make_home.py at the same address.
alarm = {'slug': 'radio-alarm-clock-app', 'bg': '/budilnik-s-radio/'}
for code in ('bg', 'en'):
    p = ROOT / path_of(alarm, code).strip('/') / 'index.html'
    p.write_text(with_menu_and_hreflang(p.read_text(encoding='utf-8'), alarm, code), encoding='utf-8')

for guide in GUIDES:
    en_path = ROOT / 'en' / guide['slug'] / 'index.html'
    en_html = en_path.read_text(encoding='utf-8')
    other = [g for g in GUIDES if g is not guide][0]

    # BG and EN pages: 9-language menu + full hreflang (text untouched).
    for code in ('bg', 'en'):
        p = ROOT / path_of(guide, code).strip('/') / 'index.html'
        p.write_text(with_menu_and_hreflang(p.read_text(encoding='utf-8'), guide, code), encoding='utf-8')
    en_html = (ROOT / 'en' / guide['slug'] / 'index.html').read_text(encoding='utf-8')

    for code in EXTRA:
        values = json.loads((I18N / (code + '.json')).read_text(encoding='utf-8'))
        assert len(values) == len(keys), (code, len(values))
        html = en_html
        for i in order:
            if keys[i] in html:
                html = html.replace(keys[i], values[i])
        for i, k in enumerate(keys):
            if k != values[i] and k in html:
                raise SystemExit('%s/%s: untranslated text left: %s' % (code, guide['slug'], k[:70]))
        html = html.replace('<html lang="en">', '<html lang="%s">' % ('sr-Latn' if code == 'sr' else code), 1)
        html = html.replace(SITE + '/en/' + guide['slug'] + '/', SITE + path_of(guide, code))
        html = html.replace('href="/en/"', 'href="/%s/"' % code)
        follow = json.loads((ROOT / '_tools/i18n' / (code + '.json')).read_text(encoding='utf-8'))['Follow us']
        html = html.replace('<span>Follow us</span>', '<span>%s</span>' % follow)
        html = html.replace('href="/en/features/"', 'href="/%s/features/"' % code)
        html = html.replace('href="/en/%s/"' % other['slug'], 'href="%s"' % path_of(other, code))
        html = html.replace('utm_campaign%3D' + guide['campaign'] + '_en', 'utm_campaign%3D' + guide['campaign'] + '_' + code)
        html = html.replace('player.driveradio.app/?lang=en', 'player.driveradio.app/?lang=' + code)
        html = html.replace("localStorage.setItem('driveStudioLang', 'en')", "localStorage.setItem('driveStudioLang', '%s')" % code)
        html = with_menu_and_hreflang(html, guide, code)
        out = ROOT / code / guide['slug'] / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding='utf-8')
        print('wrote', out.relative_to(ROOT))

# sitemap.xml: one entry per language for both guides, all with full alternates.
sitemap_path = ROOT / 'sitemap.xml'
sitemap = sitemap_path.read_text(encoding='utf-8')
guide_locs = {SITE + path_of(g, c) for g in GUIDES for c, _ in LANGS}
for block in re.findall(r'  <url>\n.*?</url>\n', sitemap, re.S):
    if re.search(r'<loc>(.*?)</loc>', block).group(1) in guide_locs:
        sitemap = sitemap.replace(block, '')
blocks = ''
for g in GUIDES:
    alt = ''.join('    <xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>\n' % (c, SITE, path_of(g, c)) for c, _ in LANGS)
    alt += '    <xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>\n' % (SITE, path_of(g, 'en'))
    for c, _ in LANGS:
        blocks += '  <url>\n    <loc>%s%s</loc><lastmod>%s</lastmod>\n%s  </url>\n' % (SITE, path_of(g, c), TODAY, alt)
sitemap = sitemap.replace('</urlset>', blocks + '</urlset>')
sitemap_path.write_text(sitemap, encoding='utf-8')
print('updated sitemap.xml guide entries')
