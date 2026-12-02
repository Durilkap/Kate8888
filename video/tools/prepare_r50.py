#!/usr/bin/env python3
"""Рилс 50 (челлендж Лилии, день 14 «Влог», 02.12): «Работаю 5/2, но успеваю всё. Один мой день».

Цель влога: вариант 3 задания (мотивация на обычном графике). Работу и офис не показываем подробно (решение Кати 26.10):
одна фотография за рабочим столом (уже публиковалась на обложке дня 7, документы срезаны).
Исходники (в git не попадают): work/r50/take/v1-v6 (Катя 02.12: собирается в зелёном костюме, аппликатор, утро на полу
с собакой, выходит в шубе, самомассаж лица, растяжка), прошлые: r43 фото в офисе, r49 фото в студии, r47 розы, r49 коридор.
Кофе из рилса про сырники на диске не сохранился (контейнер перезапускался).
Пишет public/r50/<имя>.mp4|jpg (1080x1920, 30 к/с, без звука). Использование (из video/): python3 tools/prepare_r50.py
"""
import os, subprocess

T = 'work/r50/take'
SOFT = 'colorbalance=rm=-0.03:bm=0.03:rh=-0.02:bh=0.02,eq=contrast=1.05:saturation=1.03'
CLIPS = [  # (файл, имя, начало, длительность, доп. кадрирование до вписывания)
    # Катя 02.12: «Выбери лучшие кадры, возьми ещё тренировку и собаку», «Смотри, чтобы лицо везде было в красивом ракурсе»:
    # кадры с камерой снизу (выхожу из дома, аппликатор на коленях) убраны
    (f'{T}/v3.mp4', 'wake', 38.6, 5.0, ''),       # 7:20 отдаю напряжение полу: лёжа на спине, рядом собака (сверху); Катя: «на полу длиннее»
    (f'{T}/v2.mp4', 'mat', 27.0, 3.0, ''),        # 7:40 пространство намерений: ладонями на аппликаторе (Катя 02.12)
    (f'{T}/v5.mp4', 'face', 17.6, 2.6, ''),       # 7:00 массаж лица: кадр из самого конца (Катя), руки опускаются, лицо спокойное
    ('work/r49/new/v1.mp4', 'dog', 0.2, 2.8, 'crop=620:1102:100:0,'),  # прогулка с собакой (прохожий слева срезан)
    (f'{T}/v4.mp4', 'suit', 2.0, 2.8, ''),        # 8:00 одеваюсь: надеваю сапоги в прихожей (Катя: «возьми оттуда, где обуваю сапоги и надеваю шубу»)
    (f'{T}/v4.mp4', 'fur1', 20.8, 1.8, ''),       # надеваю шубу (то же видео)
    (f'{T}/v4.mp4', 'fur2', 28.0, 1.6, ''),       # застёгиваю шубу
    ('work/r50/take2/w1.mov', 'office', 6.3, 3.0, 'crop=771:1371:150:500,'),  # работа: только вид сбоку (Катя 02.12), 6,3-9,3 с; потолок и монитор срезаны
    (f'{T}/v6.mp4', 'cubes1', 4.0, 1.4, ''),      # 7:20 на животе, упражнения для лица на кубиках, щека на кубике
    (f'{T}/v6.mp4', 'cubes2', 9.1, 1.4, ''),      # то же, второй заход
    ('work/r50/take3/z1.mp4', 'water', 11.0, 2.6, ''),      # 6:40 стакан воды (кухня)
    ('work/r50/take3/z1.mp4', 'breakfast', 40.0, 2.1, ''),  # 6:40 завтрак
]
PHOTOS = [  # (файл, имя)
    ('public/r49/gym.jpg', 'gym'),             # зал (студия, коврик с названием и зеркало с тренером срезаны)
]


def main():
    os.makedirs('public/r50', exist_ok=True)
    for f, n, ss, d, pre in CLIPS:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', f, '-an', '-vf',
                        f'{pre}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{SOFT},format=yuv420p,fps=30',
                        '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-map_metadata', '-1', f'public/r50/{n}.mp4'], check=True)
    for f, n in PHOTOS:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-vf', 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920',
                        '-q:v', '2', f'public/r50/{n}.jpg'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'public/r47/roses.mp4', '-an', '-c', 'copy', 'public/r50/roses.mp4'], check=True)
    # ужин (Катя 02.12, фото): срезана бумага с названием ресторана сверху слева и бокал справа
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/r50/take3/dinner.jpg', '-vf', 'crop=787:1400:347:600,scale=1080:1920:flags=lanczos',
                    '-q:v', '2', 'public/r50/dinner.jpg'], check=True)
    # прогулка с собакой после работы (Катя 02.12 прислала вечернее видео): убегает вперёд, потом собака бежит к камере
    for n, ss, d in (('walk1', 4.0, 2.5), ('walk2', 10.2, 1.6)):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', 'work/r50/take3/dog2.mp4', '-an', '-vf',
                        f'scale=1080:1920:flags=lanczos,{SOFT},format=yuv420p,fps=30', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium',
                        f'public/r50/{n}.mp4'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'public/r50/walk1.mp4', '-i', 'public/r50/walk2.mp4', '-filter_complex',
                    '[0:v][1:v]concat=n=2:v=1[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', 'public/r50/walk.mp4'], check=True)
    # вечер в кровати с собакой и котами (фото Кати): полка с фотографиями людей сверху и пульт справа срезаны
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/r50/take3/night.jpg', '-vf', 'crop=1280:2276:0:300,scale=1080:1920:flags=lanczos',
                    '-q:v', '2', 'public/r50/night.jpg'], check=True)
    # шуба: два куска подряд одним клипом
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'public/r50/fur1.mp4', '-i', 'public/r50/fur2.mp4', '-filter_complex',
                    '[0:v][1:v]concat=n=2:v=1[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', 'public/r50/fur.mp4'], check=True)
    # вода и завтрак одним клипом (одна подпись 6:40)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'public/r50/water.mp4', '-i', 'public/r50/breakfast.mp4', '-filter_complex',
                    '[0:v][1:v]concat=n=2:v=1[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', 'public/r50/morning.mp4'], check=True)
    # кубики: два захода подряд одним клипом
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'public/r50/cubes1.mp4', '-i', 'public/r50/cubes2.mp4', '-filter_complex',
                    '[0:v][1:v]concat=n=2:v=1[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', 'public/r50/cubes.mp4'], check=True)
    print('видео', len(CLIPS), 'фото', len(PHOTOS))


if __name__ == '__main__':
    main()
