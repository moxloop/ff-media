"""E15 Facebook image post, 1080x1350. Run from anywhere: python3 make_fb_image.py
Uses the episode's own block faces and logo (../full-episode). 1 block = 1 year, rule-of-72 estimates."""
import math, os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(H, '..', 'full-episode')
F = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
BG, PANEL, WHITE, GREY = '#0F1218', '#1F2230', '#F5F3EE', '#B9BCC6'
ORG, BLUE, GRN, RED = '#FF8A1F', '#1E90FF', '#50C88C', '#FF6B57'
ROWS = [('Savings at 2.68%', 'average easy access', 2.68, 'about 27 years', BLUE, 'bl'),
        ('Shopping prices up 3.6%', 'a year, to November 2026', 3.6, 'about 20 years', ORG, 'or'),
        ('6% growth', 'our example, not a forecast', 6, '12 years', GRN, 'gr'),
        ('Card debt at 21.48%', 'nothing paid', 21.48, 'under 4 years', RED, 'rd')]
assert [round(72 / r[2]) for r in ROWS] == [27, 20, 12, 3]
assert math.log(2) / math.log(1.2148) < 4 and 72 / 21.48 < 4
im = Image.new('RGB', (1080, 1350), BG); d = ImageDraw.Draw(im)
def font(w, s): assert s >= 32; return ImageFont.truetype(F % w, s)
def text(x, y, s, w, size, col, al='l'):
    f = font(w, size); n = d.textlength(s, font=f)
    x = x - n if al == 'r' else x - n / 2 if al == 'c' else x
    assert x >= 60 and x + n <= 1020, (s, n)
    d.text((x, y), s, font=f, fill=col); return n
logo = Image.open(os.path.join(K, 'logo.png')); logo = logo.resize((300, round(300 * logo.height / logo.width)), Image.LANCZOS)
im.paste(logo, (72, 56), logo)
text(72, 142, 'How long until money doubles?', 'Bold', 58, WHITE)
text(72, 222, '72 ÷ yearly rate', 'ExtraBold', 112, ORG)
text(72, 362, '= roughly the years to double', 'SemiBold', 48, WHITE)
d.rounded_rectangle((60, 444, 1020, 1068), 24, fill=PANEL)
text(540, 462, '1 block = 1 year', 'Regular', 32, GREY, 'c')
S, X0, y = 33, 84, 520
for name, sub, rate, years, col, key in ROWS:
    n = text(X0, y, name, 'Bold', 34, col)
    text(996, y, years, 'ExtraBold', 36, WHITE, 'r')
    text(X0, y + 42, sub, 'Regular', 32, GREY)
    face = Image.open(os.path.join(K, f'k_{key}.png')).resize((S, S), Image.LANCZOS)
    w = round(72 / rate * S); strip = Image.new('RGB', (w, S))
    for i in range(math.ceil(72 / rate)):
        strip.paste(face, (i * S, 0)); ImageDraw.Draw(strip).rectangle((i * S, 0, i * S + S - 1, S - 1), outline=PANEL, width=2)
    assert X0 + w <= 996
    im.paste(strip, (X0, y + 84))
    y += 135
for i, s in enumerate(['Estimates, figures at 31 December 2026.',
                       'Rates held steady, before tax and fees.',
                       'Investments can fall as well as rise.',
                       'Sources: Moneyfacts, ONS, Bank of England.']):
    text(72, 1090 + i * 42, s, 'Regular', 32, GREY)
text(540, 1284, 'General information only, not financial advice.', 'Medium', 32, WHITE, 'c')
im.save(os.path.join(H, 'e15_image_post.png'))
