"""Weekly remix engine: builds a 1080x1920 reel from cleaned source shots.

Each client script gives:
  shots  - list of dict(src, a, b, spd=1, pre=None, crop=None, panel=None)
           crop  = "w:h:x:y" in source pixels (to stay clear of burned-in text/logos)
           pre   = extra ffmpeg filters applied before the crop (e.g. delogo)
           panel = dict(y=, h=, bg=) shows the shot as a framed window instead of full screen
  trans  - one xfade transition name per cut (e.g. 'slideleft', 'circleopen', 'zoomin', 'fade', 'cut')
  layers - list of dict(png, t0, t1, anim='up'|'left'|'right'|'fade'|'none')
  music  - dict(src, start=0, fade_out=2.0)
The engine animates the overlays (slide + fade), cuts the music to length and writes <out>_raw.mp4.
"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = '/home/user/eventia'
SRC = R + '/footage/src/'
LOGOS = R + '/footage/logos/'
CF = '/mnt/skills/examples/canvas-design/canvas-fonts/'
W, H, FPS = 1080, 1920, 30
FONT = {
    'playfair': R + '/reel/assets/fonts/PlayfairDisplay-Bold.ttf',
    'cinzel': R + '/reel/assets/fonts/Cinzel-Bold.ttf',
    'lora': R + '/reel/assets/fonts/Lora-SemiBold.ttf',
    'lora_it': CF + 'Lora-Italic.ttf',
    'lora_bi': CF + 'Lora-BoldItalic.ttf',
    'mont': R + '/thailand/assets/fonts/Montserrat-SemiBold.ttf',
    'mont_xb': R + '/thailand/assets/fonts/Montserrat-ExtraBold.ttf',
    'pacifico': R + '/thailand/assets/fonts/Pacifico-Regular.ttf',
    'poppins': R + '/thailand/assets/fonts/Poppins-Medium.ttf',
    'poppins_sb': R + '/thailand/assets/fonts/Poppins-SemiBold.ttf',
    'italiana': CF + 'Italiana-Regular.ttf',
    'inter_l': '/usr/share/fonts/opentype/inter/Inter-Light.otf',
    'inter_m': '/usr/share/fonts/opentype/inter/Inter-Medium.otf',
    'inter_xl': '/usr/share/fonts/opentype/inter/Inter-ExtraLight.otf',
    'inter_b': '/usr/share/fonts/opentype/inter/Inter-Bold.otf',
    'jb': CF + 'JetBrainsMono-Bold.ttf',
    'jb_r': CF + 'JetBrainsMono-Regular.ttf',
    'outfit': CF + 'Outfit-Bold.ttf',
    'outfit_r': CF + 'Outfit-Regular.ttf',
    'instr_it': CF + 'InstrumentSerif-Italic.ttf',
    'instr': CF + 'InstrumentSerif-Regular.ttf',
    'noto_b': '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf',
    'dejavu': '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
    'pf_it': R + '/tools/weekly/fonts/playfair-display-latin-400-italic.woff2',
}


def f(name, size):
    return ImageFont.truetype(FONT[name], size)


def tw(d, t, fnt, sp=0):
    return sum(d.textlength(c, font=fnt) for c in t) + sp * max(0, len(t) - 1)


def text(d, x, y, t, fnt, fill, sp=0, anchor='l'):
    w = tw(d, t, fnt, sp)
    x = x - w / 2 if anchor == 'm' else (x - w if anchor == 'r' else x)
    for c in t:
        d.text((x, y), c, font=fnt, fill=fill)
        x += d.textlength(c, font=fnt) + sp
    return w


def shadowed(im, fn, blur=14, alpha=200):
    """draw fn twice: blurred black copy underneath, then the real thing (fn(d, colour_or_None))."""
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    fn(ImageDraw.Draw(sh), (0, 0, 0, alpha))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    fn(ImageDraw.Draw(im), None)


def grad(im, y0, y1, a0, a1, col=(0, 0, 0), power=1.3):
    d = ImageDraw.Draw(im)
    for y in range(y0, y1):
        k = (y - y0) / max(1, y1 - y0)
        k = k ** power if a1 > a0 else 1 - (1 - k) ** power
        d.line([(0, y), (W, y)], fill=col + (int(a0 + (a1 - a0) * k),))


def logo(name, w=None, h=None, whiten_dark=False, whiten_blue=False):
    im = Image.open(LOGOS + name + '.png').convert('RGBA')
    if w:
        im = im.resize((w, im.height * w // im.width), Image.LANCZOS)
    elif h:
        im = im.resize((im.width * h // im.height, h), Image.LANCZOS)
    if whiten_dark or whiten_blue:
        px = im.load()
        for y in range(im.height):
            for x in range(im.width):
                r, g, b, a = px[x, y]
                if a and ((whiten_dark and max(r, g, b) < 110) or (whiten_blue and b > r + 30)):
                    px[x, y] = (255, 255, 255, a)
    return im


def place_logo(im, lg, x, y, shadow=0.75, blur=8):
    sh = Image.new('RGBA', lg.size, (0, 0, 0, 0))
    sh.putalpha(lg.getchannel('A').point(lambda v: int(v * shadow)))
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0))
    layer.alpha_composite(sh, (x, y + 3))
    im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(blur)))
    im.alpha_composite(lg, (x, y))


def canvas():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))


class Reel:
    def __init__(self, name, outdir):
        self.name = name
        self.dir = outdir
        os.makedirs(outdir + '/ov', exist_ok=True)
        self.layers = []

    def save(self, im, key):
        p = f'{self.dir}/ov/{key}.png'
        im.save(p)
        return p

    def layer(self, im, key, t0, t1, anim='up', fin=0.45, fout=0.3):
        self.layers.append(dict(png=self.save(im, key), t0=t0, t1=t1, anim=anim, fin=fin, fout=fout))

    def plan(self, shots, trans, td=0.45):
        self.shots, self.trans, self.td = shots, trans, td
        # whole frames only, and a one-frame overlap for hard cuts, so every xfade offset falls inside its first input
        self.lens = [round((s['b'] - s['a']) / s.get('spd', 1) * FPS) / FPS for s in shots]
        st = [0.0]
        for i, L in enumerate(self.lens[:-1]):
            st.append(round(st[-1] + L - (1 / FPS if trans[i] == 'cut' else td), 4))
        self.starts = st
        self.dur = round(st[-1] + self.lens[-1], 3)
        return st, self.dur

    def build(self, music, grade='eq=contrast=1.05:saturation=1.06', push=0.05):
        ins, fc = [], []
        for i, s in enumerate(self.shots):
            L = self.lens[i]
            ins += ['-i', SRC + s['src'] + '.mp4']
            ch = f"[{i}:v]trim={s['a']}:{s['b'] + 0.2},setpts=(PTS-STARTPTS)/{s.get('spd', 1)},fps={FPS},trim=duration={L:.4f},setpts=PTS-STARTPTS"
            if s.get('pre'):
                ch += ',' + s['pre']
            if s.get('crop'):
                w_, h_, x_, y_ = s['crop'].split(':')
                ch += f",crop={w_}:{h_}:{x_}:{y_}"
            pn = s.get('panel')
            if pn:
                ch += (f",scale=1080:{pn['h']}:flags=lanczos,{grade}[p{i}];color=c={pn.get('bg', '0x101b31')}:s=1080x1920:r={FPS}:d={L:.3f}[bg{i}];"
                       f"[bg{i}][p{i}]overlay=0:'{pn['y']}-18*t/{L:.3f}':shortest=1,setsar=1,format=yuv420p[s{i}]")
            else:
                zw, zh = int(W * (1 + push)) // 2 * 2, int(H * (1 + push)) // 2 * 2
                ch += (f",scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},scale={zw}:{zh}:flags=lanczos,"
                       f"crop={W}:{H}:'{(zw - W) // 2}':'{zh - H}*(1-t/{L:.3f})',{grade},setsar=1,format=yuv420p[s{i}]")
            fc.append(ch)
        last = 's0'
        for i in range(1, len(self.shots)):
            t = self.trans[i - 1]
            off = self.starts[i]
            if t == 'cut':
                fc.append(f'[{last}][s{i}]xfade=transition=fade:duration={1 / FPS:.4f}:offset={off:.4f}[x{i}]')
            else:
                fc.append(f'[{last}][s{i}]xfade=transition={t}:duration={self.td}:offset={off:.4f}[x{i}]')
            last = f'x{i}'
        n = len(self.shots)
        for k, L_ in enumerate(self.layers):
            ins += ['-loop', '1', '-t', str(self.dur), '-i', L_['png']]
            a, b = L_['t0'], L_['t1']
            ch = f"[{n + k}]format=rgba"
            if L_['fin']:
                ch += f",fade=in:st={a:.3f}:d={L_['fin']}:alpha=1"
            if L_['fout'] and b < self.dur - 0.05:
                ch += f",fade=out:st={b - L_['fout']:.3f}:d={L_['fout']}:alpha=1"
            fc.append(ch + f'[o{k}]')
            e = f"pow(1-min(1,(t-{a:.3f})/0.55),3)"
            xy = {'up': f"0:'70*{e}'", 'left': f"'-90*{e}':0", 'right': f"'90*{e}':0"}.get(L_['anim'], '0:0')
            fc.append(f"[{last}][o{k}]overlay={xy}:enable='between(t,{a:.3f},{b:.3f})'[m{k}]")
            last = f'm{k}'
        fc.append(f'[{last}]fade=in:st=0:d=0.25,fade=out:st={self.dur - 0.5:.3f}:d=0.5,format=yuv420p[out]')
        ins += ['-ss', str(music.get('start', 0)), '-t', str(self.dur), '-i', SRC + music['src'] + '.mp4' if not music['src'].endswith('.wav') else music['src']]
        fo = music.get('fade_out', 2.0)
        fc.append(f"[{n + len(self.layers)}:a]aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS,afade=in:d=0.2,afade=out:st={self.dur - fo:.3f}:d={fo}[aout]")
        out = f'{self.dir}/{self.name}_raw.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[out]', '-map', '[aout]',
                        '-t', str(self.dur), '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-maxrate', '10M', '-bufsize', '20M',
                        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                        '-colorspace', 'bt709', '-movflags', '+faststart', out], check=True)
        return out

    def finish(self, deliver_path):
        """loudness to -14 LUFS and the Reels delivery check (ffmpeg-skill)."""
        S = R + '/.claude/skills/ffmpeg-skill/scripts'
        raw = f'{self.dir}/{self.name}_raw.mp4'
        if os.path.exists(deliver_path):   # our own earlier render of this reel, never source footage
            os.remove(deliver_path)
        subprocess.run(['python3', S + '/loudness.py', raw, '-I', '-14', '-o', deliver_path], check=True, capture_output=True)
        chk = subprocess.run(['python3', S + '/check.py', deliver_path, '--platform', 'reels'], capture_output=True, text=True)
        last = [l for l in chk.stdout.splitlines() if 'checks' in l or 'FAIL' in l]
        print(self.name, self.dur, 's |', ' / '.join(last))

    def contact(self, times, path, w=200):
        raw = f'{self.dir}/{self.name}_raw.mp4'
        tiles = []
        times = [t for t in times if t < self.dur - 0.05]
        for t in times:
            p = f'{self.dir}/ov/_t{t}.png'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', raw, '-frames:v', '1', '-vf', f'scale={w}:-1', p], check=True)
            tiles.append(Image.open(p))
        sheet = Image.new('RGB', (w * len(tiles), tiles[0].height))
        for i, t in enumerate(tiles):
            sheet.paste(t, (i * w, 0))
        sheet.save(path)
