"""Make a vertical (1080x1920) read-along video for one picture book.

Usage: python3 make_book_video.py BOOK_DIR OUT.mp4 NO TITLE [QUESTION_PAGE]
BOOK_DIR has index.html (const P=[...]), images/s1..s8.jpg, audio/zh0..7.mp3, en0..7.mp3,
and optionally audio/mimi_q_zh{n}.mp3 etc. for the ending question.
"""
import json, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

BOOK, OUT, NO, TITLE = sys.argv[1:5]
QP = int(sys.argv[5]) if len(sys.argv) > 5 else 1  # 0-based page for Mimi's question

W, H = 1080, 1920
EN_OFF = (92, 80, 72)
BG, INK, MUTE, GOLD, SUN = (247, 243, 234), (58, 47, 42), (165, 152, 138), (198, 163, 106), (246, 206, 90)
SANS = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
SANS_R = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
f = lambda p, s, i=2: ImageFont.truetype(p, s, index=i) if p.endswith('ttc') else ImageFont.truetype(p, s)

html = open(os.path.join(BOOK, 'index.html'), encoding='utf-8').read()
js = re.search(r'const P=(\[[\s\S]*?\]);', html).group(1)
P = json.loads(subprocess.run(['node', '-e', f'console.log(JSON.stringify({js}))'], capture_output=True, text=True, check=True).stdout)

tmp = tempfile.mkdtemp()
dur = lambda p: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)


def wrap(text, font, width, cjk):
    lines, cur = [], ''
    units = list(text) if cjk else text.split(' ')
    for u in units:
        t = cur + u if cjk else (cur + ' ' + u).strip()
        if font.getlength(t) > width and cur:
            if cjk and u in '，。！？、；：”）…—':  # no punctuation at line start
                lines.append(cur[:-1]); cur = cur[-1] + u
            elif cjk and cur[-1] in '“（《「':  # no opening quote at line end
                lines.append(cur[:-1]); cur = cur[-1] + u
            else:
                lines.append(cur); cur = u
        else:
            cur = t
    if cur: lines.append(cur)
    return lines


def frame(img_path, zh, en, active, page, path, card=None):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    # header
    d.rectangle([0, 0, W, 170], fill=(232, 213, 163))
    d.text((W / 2, 62), TITLE, font=f(SANS, 50), fill=INK, anchor='mm')
    d.text((W / 2, 128), f'咪咪讲故事 · {NO} · Mimi\'s Story', font=f(SANS_R, 30), fill=(107, 93, 82), anchor='mm')
    # picture
    pic = Image.open(img_path).convert('RGB'); pw = W - 60
    pic = pic.resize((pw, round(pic.height * pw / pic.width)))
    mask = Image.new('L', pic.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, *pic.size], 28, fill=255)
    im.paste(pic, (30, 210), mask); y = 210 + pic.height + 70
    area = H - 170 - y  # space above the page dots
    if card:  # Mimi's question / answer / ending cards
        hgt = sum(len(wrap(t, fo, W - 160, not t.isascii())) * (fo.size + 22) + 26 for t, fo, _ in card)
        y += max(0, (area - hgt) // 2)
        for txt, font, col in card:
            for ln in wrap(txt, font, W - 160, not txt.isascii()):
                d.text((W / 2, y), ln, font=font, fill=col, anchor='ma'); y += font.size + 22
            y += 26
    else:
        fz, fe = f(SANS, 74), f(SERIF, 58)
        zl = [l for part in zh.split('<br>') for l in wrap(part, fz, W - 140, True)]
        el = wrap(en, fe, W - 140, False)
        hgt = len(zl) * (fz.size + 24) + len(el) * (fe.size + 18) + 120
        y += max(0, (area - hgt) // 2)
        for lines, font, key, gap in ((zl, fz, 'zh', 24), (el, fe, 'en', 18)):
            on = active == key
            top = y
            if on:
                hh = len(lines) * (font.size + gap) + 30
                d.rounded_rectangle([40, top - 20, W - 40, top + hh - 10], 26, fill=(255, 241, 196))
            for ln in lines:
                d.text((70, y), ln, font=font, fill=(INK if on else MUTE) if key == 'zh' else (INK if on else EN_OFF)); y += font.size + gap
            y += 60
    # page dots
    if page is not None:
        n = len(P); x0 = W / 2 - (n - 1) * 22
        for i in range(n):
            c = GOLD if i == page else (212, 196, 168)
            r = 11 if i == page else 8
            d.ellipse([x0 + i * 44 - r, H - 110 - r, x0 + i * 44 + r, H - 110 + r], fill=c)
    im.save(path)


segs = []  # (png, [audio files], pad_after_seconds)
def seg(png, audio, pad): segs.append((png, audio, pad))

A = lambda n: os.path.join(BOOK, 'audio', n + '.mp3')
img = lambda i: os.path.join(BOOK, 'images', f's{i + 1}.jpg')

# opening card
p = f'{tmp}/c0.png'
frame(img(0), '', '', None, None, p, card=[(TITLE, f(SANS, 74), INK), ('咪咪讲故事 · ' + NO, f(SANS_R, 48), (107, 93, 82)), ("Mimi's Story Time", f(SERIF, 54), EN_OFF)])
seg(p, [], 2.5)
for i, pg in enumerate(P):
    for key, pad in (('zh', 0.6), ('en', 1.0)):
        p = f'{tmp}/p{i}{key}.png'; frame(img(i), pg['zh'], pg['en'], key, i, p)
        seg(p, [A(f'{key}{i}')], pad)
# Mimi's question (only if recorded)
q = P[QP]
if QP >= 0:
    voiced = os.path.exists(A(f'mimi_q_zh{QP}'))  # recorded Mimi voice, else words only
    fq, fe = f(SANS, 72), f(SERIF, 58)
    p = f'{tmp}/q.png'; frame(img(QP), '', '', None, None, p, card=[('咪咪问', f(SANS, 54), GOLD), (q['q'], fq, INK), (q['qe'], fe, EN_OFF)])
    if voiced:
        seg(p, [A(f'mimi_q_zh{QP}')], 0.5)
        if os.path.exists(A(f'mimi_q_en{QP}')): seg(p, [A(f'mimi_q_en{QP}')], 0.3)
    else:
        seg(p, [], 4.0)
    p = f'{tmp}/think.png'; frame(img(QP), '', '', None, None, p, card=[('咪咪问', f(SANS, 54), GOLD), (q['q'], fq, INK), (q['qe'], fe, EN_OFF), ('想一想… Think…', f(SANS, 60), GOLD)])
    seg(p, [], 3.0)
    zh_a, en_a = re.match(r'([^A-Za-z]*)(.*)', q['a']).groups()
    p = f'{tmp}/a.png'; frame(img(QP), '', '', None, None, p, card=[('答案 · Answer', f(SANS, 54), GOLD), (zh_a.strip(), fq, INK), (en_a.strip(), fe, EN_OFF)])
    ans = [n for n in (f'mimi_a_zh{QP}', f'mimi_a_en{QP}') if os.path.exists(A(n))] if voiced else []
    if ans:
        for n in ans: seg(p, [A(n)], 0.5 if n.startswith('mimi_a_zh') else 1.0)
    else:
        seg(p, [], 4.0)
# ending card
p = f'{tmp}/end.png'
frame(img(len(P) - 1), '', '', None, None, p, card=[('咪咪：故事讲完啦！', f(SANS, 72), INK), ('Mimi: The End!', f(SERIF, 58), EN_OFF)])
seg(p, [], 2.5)

# build each segment, then join
parts = []
for k, (png, audio, pad) in enumerate(segs):
    out = f'{tmp}/s{k:03d}.mp4'
    d = sum(dur(a) for a in audio) + pad
    cmd = ['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', '25', '-i', png]
    if audio:
        cmd += ['-i', audio[0], '-filter_complex', f'[1:a]aresample=44100,apad,atrim=0:{d:.3f}[a]', '-map', '0:v', '-map', '[a]']
    else:
        cmd += ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-map', '0:v', '-map', '1:a']
    cmd += ['-t', f'{d:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'stillimage', '-pix_fmt', 'yuv420p',
            '-r', '25', '-c:a', 'aac', '-b:a', '128k', '-ac', '2', '-ar', '44100', out]
    subprocess.run(cmd, check=True); parts.append(out)
open(f'{tmp}/list.txt', 'w').write(''.join(f"file '{x}'\n" for x in parts))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', '-c', 'copy', '-movflags', '+faststart', OUT], check=True)
print(OUT, round(dur(OUT), 1), 's', tmp)
