#!/usr/bin/env python3
"""Рилс 48 (челлендж Лилии, день 12, «Удалю это видео через 24 часа ⏳», бонус ФЛАГИ, 30.11).

Дубли Кати (work/r48/take, в git не попадают), белая рубашка, одна комната: t1 стоя, t2 ближе, t3 с конфетой
(оговорки: «через два четыре часа», «были были»), t4 стоя, рубашка завязана, виден красный топ (Катя: «Так задумано»;
в t4 нет «с примерами из его же сообщений» и обрезан конец «только 24 часа»).
Катя: «Выбери лучшие кадры, смотри за лицом... И по свету тоже». Сравнение лиц по фразам 30.11: чередуем t2 (ближе) и t4
(красный топ), как две камеры: хук t2, боль t4, решение t2, «Смотрите, проверила на примере» t4, [запись экрана],
«Копируешь...» t4, призыв t2. Границы блоков по провалам громкости между фразами (в обоих дублях); паузы внутри от 0,2 с
вырезаны (порог -45 дБ, у слова 0,06 с). Цвет как в дне 10 (версия 4): теплее, без дымки, чётче.
Кадр: t2 приближение 1,23 (меньше кровати слева), t4 приближение 1,23 (кровать слева за кадром).
Пишет public/r48/talk.mp4 и public/r48/timeline.json. Использование (из video/): python3 tools/prepare_r48.py [--covers: только кадры обложек public/r48/cover*.jpg]
"""
import json, os, subprocess
import numpy as np

TAKE = 'work/r48/take/{}.mp4'
THR, MIN_GAP, PAD = -45.0, 0.20, 0.06
CROP = {'t2': 'crop=880:1564:160:309',
        't4': 'crop=880:1564:200:92'}
# Катя 30.11: «Убери желтизну с видео, сделай светокоррекцию»: без тёплого фильтра, жёлтый убран балансом
# (меньше красного, больше синего в тенях, полутонах и светах), рубашка белая; без дымки и чётче, как в дне 10
GRADE = "colorbalance=rs=-0.03:bs=0.04:rm=-0.04:gm=-0.01:bm=0.05:rh=-0.03:bh=0.04,colorlevels=rimin=0.06:gimin=0.06:bimin=0.06,curves=all='0/0 0.25/0.21 0.5/0.5 0.8/0.79 1/0.96',eq=contrast=1.08:saturation=0.98,unsharp=5:5:0.9:5:5:0"
# блоки: (дубль, начало, конец) в тишине между фразами (огибающая громкости 30.11)
# запись экрана (Катя 30.11, ChatGPT, 8,1 с, 1320x2868): срезаны статус-бар, заголовок папки «Работа» (проверка: история и
# работа в кадр не попадают) и поле ввода с названием сервиса (проверка: реклама); замедлена до 0,56 (текст читается, ролик 45 с).
# Вставляется после блока 3 «Смотрите, проверила на примере»; звук на это время тихий (музыку Катя ставит в Instagram).
SCREEN = ('work/r48/screen/s1.mp4', 'crop=1254:2230:33:330', 0.56)
SCREEN_AFTER = None  # Катя 30.11: «слова копируешь/вставляешь сделать поверх записи экрана, не нравится эта пауза»: запись экрана
# теперь поверх голоса (src/FlagiReel.tsx, tools/cards_r48.py), в talk.mp4 не вставляется
SECTIONS = [
    ('t2', 1.13, 5.32),    # «Короче, я удалю это видео через 24 часа, потому что мужчины мне этого не простят»
    ('t4', 5.56, 11.02),   # «Сколько раз вы гадали... красные флаги были уже в первой переписке»
    ('t2', 11.12, 21.70),  # «Я сделала промт для нейросети... с примерами из его же сообщений»
    ('t4', 21.70, 23.44),  # «Смотрите, проверила на примере» (дальше запись экрана)
    ('t4', 23.72, 28.77),  # «Копируешь, вставляешь переписку... только имена и телефоны убирай»
    ('t2', 28.94, 33.20),  # «Пиши ФЛАГИ в комментариях, пришлю промт в директ. Только 24 часа»
]
# кадры с закрытыми глазами на склейке: держим соседний кадр с открытыми глазами (с), звук не трогаем
# обложки (30.11): паузы, спокойное лицо, губы сомкнуты, взгляд в камеру; рекомендую 1
COVERS = [('t2', 33.7), ('t4', 31.35), ('t4', 0.6)]
_ENV = {}


def env(take):
    if take not in _ENV:
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', TAKE.format(take), '-vn', '-ac', '1', '-ar', '16000',
                                          '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
        _ENV[take] = 20 * np.log10(np.sqrt((x[:len(x) // 160 * 160].reshape(-1, 160) ** 2).mean(1)) + 1e-9)
    return _ENV[take]


def section_pieces(take, a0, b0):
    """Куски речи блока [a0, b0] без пауз от MIN_GAP (границы блока заданы вручную в тишине)."""
    e = env(take)
    loud = e > THR
    i, j = int(round(a0 * 100)), min(int(round(b0 * 100)), len(e)) - 1
    while i < j and not loud[i]:
        i += 1
    while j > i and not loud[j]:
        j -= 1
    a, b = max(a0, i / 100 - PAD), min(b0, (j + 1) / 100 + PAD)
    out, s, k = [], a, i
    while k <= j:
        if not loud[k]:
            m = k
            while m <= j and not loud[m]:
                m += 1
            if (m - k) / 100 >= MIN_GAP:
                out.append((s, k / 100 + PAD))
                s = m / 100 - PAD
            k = m
        else:
            k += 1
    out.append((s, b))
    merged = []
    for p, q in out:
        if merged and merged[-1][1] - merged[-1][0] < 0.35:
            merged[-1] = (merged[-1][0], q)
        else:
            merged.append((p, q))
    return [(round(round(p * 30) / 30, 4), round(round(q * 30) / 30, 4)) for p, q in merged]


def vchain(take):
    return f"{CROP[take]},scale=1080:1920:flags=lanczos,{GRADE},scale=in_range=full:out_range=tv,format=yuv420p,fps=30"


def covers():
    for k, (take, t) in enumerate(COVERS, 1):
        sfx = '' if k == 1 else str(k)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', TAKE.format(take), '-frames:v', '1', '-vf',
                        f'scale=in_range=full:out_range=full,{CROP[take]},scale=1080:1920:flags=lanczos,{GRADE}', '-q:v', '2',
                        f'public/r48/cover{sfx}.jpg'], check=True)


def main():
    os.makedirs('public/r48', exist_ok=True)
    import sys
    if '--covers' in sys.argv:
        return covers()
    takes = sorted({s[0] for s in SECTIONS})
    idx = {k: n for n, k in enumerate(takes)}
    fc, tl, t, n = [], [], 0.0, 0
    scr_i = len(takes)
    for si, (take, a0, b0) in enumerate(SECTIONS):
        if SCREEN_AFTER is not None and si == SCREEN_AFTER + 1:
            src, crop, sp = SCREEN
            dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                                       capture_output=True, text=True).stdout) / sp
            dur = round(round(dur * 30) / 30, 4)
            fc.append(f"[{scr_i}:v]setpts=PTS/{sp},scale=in_range=full:out_range=full,{crop},scale=1080:1920:flags=lanczos,"
                      f"scale=in_range=full:out_range=tv,format=yuv420p,fps=30,trim=duration={dur},setpts=PTS-STARTPTS[v{n}];"
                      f"[0:a]atrim=0:{dur},asetpts=PTS-STARTPTS,volume=0[a{n}];")
            tl.append({'take': 'screen', 'section': 'screen', 'src': [0, dur], 'out': [round(t, 4), round(t + dur, 4)]})
            t += dur; n += 1
        for a, b in section_pieces(take, a0, b0):
            x = idx[take]
            fc.append(f"[{x}:v]trim={a:.4f}:{b:.4f},setpts=PTS-STARTPTS,{vchain(take)}[v{n}];"
                      f"[{x}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b - a - 0.02:.3f}:d=0.02[a{n}];")
            tl.append({'take': take, 'section': si, 'src': [a, b], 'out': [round(t, 4), round(t + b - a, 4)]})
            t += b - a; n += 1
    fc.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a0];[a0]highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
    inputs = sum((['-i', TAKE.format(k)] for k in takes), []) + ['-i', SCREEN[0]]
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', ''.join(fc), '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-color_range', 'tv', '-colorspace', 'bt709',
                    '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                    '-map_metadata', '-1', 'public/r48/talk.mp4'], check=True)
    json.dump(tl, open('public/r48/timeline.json', 'w'), ensure_ascii=False, indent=1)
    print(n, 'кусков,', round(t, 2), 'с;', ' | '.join(f"{x['section']}:{x['take']} {x['src'][0]}-{x['src'][1]}" for x in tl))


if __name__ == '__main__':
    main()
