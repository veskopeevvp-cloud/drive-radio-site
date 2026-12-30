# Pictures of the new look (v12) for the short homepage, from the raw phone
# screenshots in drive_radio_url/store_listing/screenshots_play_v2/raw_v12.
import pathlib
from PIL import Image, ImageDraw, ImageFilter
RAW = pathlib.Path.home() / 'Desktop/drive_radio_url/store_listing/screenshots_play_v2/raw_v12'
IMG = pathlib.Path(__file__).resolve().parent.parent / 'img'
W, H = 1200, 900


def rounded(im, r):
    m = Image.new('L', (im.width * 2, im.height * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, m.width - 1, m.height - 1), r * 2, fill=255)
    return m.resize(im.size, Image.LANCZOS)


def stage():
    bg = Image.new('RGB', (W, H), (17, 15, 14))
    glow = Image.new('RGB', (W, H), (17, 15, 14))
    ImageDraw.Draw(glow).ellipse((150, 150, 1050, 950), fill=(92, 44, 8))
    return Image.blend(bg, glow.filter(ImageFilter.GaussianBlur(170)), 0.8)


def put(bg, im, x, y, r, border=0):
    if border:
        b = Image.new('RGB', (im.width + 2 * border, im.height + 2 * border), (44, 46, 50))
        bg.paste(b, (x - border, y - border), rounded(b, r + border))
    bg.paste(im, (x, y), rounded(im, r))


def scaled(name, w, box=None):
    im = Image.open(RAW / name).convert('RGB')
    if box:
        im = im.crop(box)
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)


def save(im, name):
    im.save(IMG / name, quality=86, optimize=True, progressive=True)
    print(name, im.size, (IMG / name).stat().st_size // 1024, 'KB')


save(scaled('landscape_cover.jpg', 1800), 'new-cover.jpg')
save(scaled('landscape_list_rec.jpg', 1800), 'new-list.jpg')
save(scaled('portrait.jpg', 700), 'new-portrait.jpg')
save(scaled('alarm_ringing.jpg', 700), 'new-alarm-phone.jpg')

# Alarm: the ringing screen, phone cut at the bottom of the picture
s = stage()
put(s, scaled('alarm_ringing.jpg', 600, (0, 560, 1220, 2300)), 300, 70, 56, 5)
save(s, 'new-alarm.jpg')


def widget(name, box, w):
    k = 1159 / 900
    return scaled(name, w, tuple(round(v * k) for v in box))


s = stage()
large = widget('widget_large.jpg', (72, 177, 827, 1049), 560)
medium = widget('widget_medium.jpg', (72, 177, 827, 592), 540)
small = widget('widget_small.jpg', (72, 177, 407, 592), 262)
y = (H - large.height) // 2
put(s, large, 35, y, 34)
put(s, medium, 625, y, 34)
put(s, small, 625 + 139, y + medium.height + 32, 34)
save(s, 'new-widgets.jpg')

im = Image.open(IMG / 'android-auto-ford.jpg').convert('RGB')
save(im.crop((0, 0, 1293, 970)).resize((W, H), Image.LANCZOS), 'new-android-auto.jpg')

# Hero (Vesko 2026-12-30): the Ava Max cover, an iPhone screenshot without the
# system bar at the bottom. Source: raw_v12/iphone_cover_ava.png
im = Image.open(RAW / 'iphone_cover_ava.png').convert('RGB')
k = im.width / 900
im = im.crop([round(v * k) for v in (38, 4, 862, 390)])
save(im.resize((1800, round(im.height * 1800 / im.width)), Image.LANCZOS), 'new-hero.jpg')

# Alarm for the other languages: only the clock and the station, no Bulgarian buttons
s = stage()
put(s, scaled('alarm_ringing.jpg', 760, (0, 560, 1220, 1380)), 220, 150, 70, 6)
save(s, 'new-alarm-intl.jpg')
