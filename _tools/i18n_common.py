# Helpers for the extra-language homepages (el, it, ro, sr, tr, ru, uk).
#
# home.src.html carries every text twice: <span data-l="bg"> and <span data-l="en">.
# An extra-language page is the English page with
#   - the Bulgarian copies removed,
#   - the hidden Drive Dashcam section removed (nothing to translate until it launches),
#   - every English text replaced from _tools/i18n/<lang>.json (key = the English text).
import re

BG_ELEMENT = re.compile(r'<(span|li) data-l="bg">.*?</\1>|<img data-l="bg"[^>]*>', re.S)
EN_ELEMENT = re.compile(r'<(?P<tag>span|li) data-l="en">(?P<inner>.*?)</(?P=tag)>', re.S)
DASHCAM = re.compile(r'\s*<!-- =+ DRIVE DASHCAM =+ -->.*?</section>\n', re.S)
HIDDEN_FOOTER = re.compile(r'\s*<h4 class="brand-inline" hidden>.*?</h4>\s*<ul hidden>.*?</ul>', re.S)
HIDDEN_NAV = re.compile(r'\s*<a href="#dashcam" hidden>.*?</a>')


def strip_for_extra_lang(html):
    html = DASHCAM.sub('\n', html, count=1)
    html = HIDDEN_FOOTER.sub('', html, count=1)
    html = HIDDEN_NAV.sub('', html, count=1)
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
