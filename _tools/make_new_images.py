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

# English pictures (Vesko 2026-12-30), used for every language except Bulgarian
s = stage()
im = Image.open(RAW / 'en_alarm_ringing.jpg').convert('RGB')
k = im.width / 900
im = im.crop([round(v * k) for v in (0, 460, 900, 1745)])
put(s, im.resize((600, round(im.height * 600 / im.width)), Image.LANCZOS), 300, 70, 56, 5)
save(s, 'new-alarm-en.jpg')
save(scaled('en_alarm_ringing.jpg', 700), 'new-alarm-phone-en.jpg')
im = Image.open(RAW / 'en_alarm_settings.jpg').convert('RGB')
im = im.crop([round(v * im.width / 900) for v in (0, 90, 900, 1330)])
save(im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS), 'new-alarm-settings-en.jpg')


def widget_en(name, box, w):
    im = Image.open(RAW / name).convert('RGB')
    k = im.width / 900
    if name == 'en_widget_small.jpg':  # its status word was still in Bulgarian
        ImageDraw.Draw(im).rectangle([round(v * k) for v in (270, 200, 394, 232)], fill=im.getpixel((round(230 * k), round(215 * k))))
    im = im.crop([round(v * k) for v in box])
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)


s = stage()
large = widget_en('en_widget_large.jpg', (72, 177, 827, 1049), 560)
medium = widget_en('en_widget_medium.jpg', (72, 1091, 827, 1506), 540)
small = widget_en('en_widget_small.jpg', (72, 177, 407, 592), 262)
y = (H - large.height) // 2
put(s, large, 35, y, 34)
put(s, medium, 625, y, 34)
put(s, small, 625 + 139, y + medium.height + 32, 34)
save(s, 'new-widgets-en.jpg')
save(scaled('en_landscape_list.jpg', 1800), 'new-list-en.jpg')
save(scaled('en_portrait.jpg', 700), 'new-portrait-en.jpg')
