# Lists every English text of the homepage that the extra-language pages need
# (the hidden Drive Dashcam section is left out), as a JSON skeleton:
#   python _tools/i18n_extract.py > _tools/i18n/_strings.json
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / '_tools'))
from i18n_common import strip_for_extra_lang, EN_ELEMENT

src = (ROOT / '_tools' / 'home.src.html').read_text(encoding='utf-8')
html = strip_for_extra_lang(src)
seen = []
for m in EN_ELEMENT.finditer(html):
    inner = m.group('inner')
    if inner not in seen:
        seen.append(inner)
sys.stdout.reconfigure(encoding='utf-8')
print(json.dumps({s: '' for s in seen}, ensure_ascii=False, indent=1))
