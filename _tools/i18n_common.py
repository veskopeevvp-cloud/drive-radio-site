# Helpers for the extra-language homepages (el, it, ro, sr, tr, ru, uk).
#
# home.src.html carries every text twice: <span data-l="bg"> and <span data-l="en">.
# An extra-language page is the English page with
#   - the Bulgarian copies removed,
#   - the Drive Dashcam section, nav link, footer column and gift banner removed
#     (BG/EN only until the Dashcam texts are translated; live since 2026-12-05),
#   - every English text replaced from _tools/i18n/<lang>.json (key = the English text).
# The BG/EN pages drop the RADIO-ONLY BANNER instead (strip_for_bg_en).
import re

BG_ELEMENT = re.compile(r'<(span|li) data-l="bg">.*?</\1>|<img data-l="bg"[^>]*>', re.S)
EN_ELEMENT = re.compile(r'<(?P<tag>span|li) data-l="en">(?P<inner>.*?)</(?P=tag)>', re.S)
DASHCAM = re.compile(r'\s*<!-- =+ DRIVE DASHCAM =+ -->.*?</section>\n', re.S)
DASH_FOOTER = re.compile(r'\s*<h4 class="brand-inline dash-foot">.*?</h4>\s*<ul class="dash-foot">.*?</ul>', re.S)
DASH_NAV = re.compile(r'\s*<a href="#dashcam">.*?</a>')
DASH_BANNER = re.compile(r'<!-- DASHCAM BANNER -->.*?<!-- /DASHCAM BANNER -->\n', re.S)
APP_PICKER = re.compile(r'\s*<!-- APP PICKER -->.*?<!-- /APP PICKER -->\n', re.S)
RADIO_BANNER = re.compile(r'<!-- RADIO-ONLY BANNER -->.*?<!-- /RADIO-ONLY BANNER -->\n', re.S)


def _sub_once(rx, repl, html, what):
    out, n = rx.subn(repl, html, count=1)
    if n != 1:
        raise SystemExit('marker not found: ' + what)
    return out


def strip_for_bg_en(html):
    return _sub_once(RADIO_BANNER, '', html, 'RADIO-ONLY BANNER')


def strip_for_extra_lang(html):
    html = _sub_once(DASHCAM, '\n', html, 'DRIVE DASHCAM section')
    html = _sub_once(DASH_FOOTER, '', html, 'Dashcam footer')
    html = _sub_once(DASH_NAV, '', html, 'Dashcam nav link')
    html = _sub_once(DASH_BANNER, '', html, 'DASHCAM BANNER')
    html = _sub_once(APP_PICKER, '\n', html, 'APP PICKER')
    html = BG_ELEMENT.sub('', html)
    return html.replace('<img data-l="en" ', '<img ')


def translate(html, strings, lang):
    missing = []

    def repl(m):
        text = strings.get(m.group('inner'))
        if not text:
            missing.append(m.group('inner'))
            return m.group(0)
        return '<li>' + text + '</li>' if m.group('tag') == 'li' else text

    out = EN_ELEMENT.sub(repl, html)
    if missing:
        raise SystemExit(lang + ': ' + str(len(missing)) + ' untranslated, first: ' + missing[0][:80])
    return out
