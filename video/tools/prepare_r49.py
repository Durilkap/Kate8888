#!/usr/bin/env python3
"""Рилс 49 (челлендж Лилии, день 13, «Показываю свои образы в 42, пока не стану популярной. День 1», 01.12).

Катя: «Ты можешь сделать из тех фото и видео, которые у тебя есть?» Полных видео образа на диске нет (исходники рилса 41
не сохранились), поэтому День 1 собран как лукбук: по 1 образу на бит, из фото и спокойных кадров разговорных дублей.
Не берём: фото у зеркала (бутылка и вещи на столе, низкое разрешение), фото с подсолнухами (номер машины, телефон дилера, дети), фото с пакетом и биркой (бренды), кадры с открытым ртом и с конфетой у рта (горчичный лонгслив).
Пишет public/r49/<имя>.jpg и <имя>.mp4 (1080x1920, 30 к/с, без звука). Использование (из video/): python3 tools/prepare_r49.py
"""
import os, subprocess

NEUTRAL = ("colorbalance=rs=-0.03:bs=0.04:rm=-0.04:gm=-0.01:bm=0.05:rh=-0.03:bh=0.04,colorlevels=rimin=0.06:gimin=0.06:bimin=0.06,"
           "curves=all='0/0 0.25/0.21 0.5/0.5 0.8/0.79 1/0.96',eq=contrast=1.08:saturation=0.98,unsharp=5:5:0.9:5:5:0")  # как день 12, без желтизны
CAR = ("colortemperature=temperature=5600:mix=0.5,colorlevels=rimin=0.06:gimin=0.06:bimin=0.06,"
       "curves=all='0/0 0.25/0.21 0.5/0.48 0.8/0.76 1/0.93',eq=contrast=1.08:saturation=1.1,unsharp=5:5:0.9:5:5:0")  # день 10, версия 4
PHOTO = 'eq=contrast=1.04:saturation=1.03'
# фото: (файл, имя, crop x, y, w, h или None)
PHOTOS = [
    ('work/r47/photo/p8.jpg', 'tulips', None),                 # тюльпаны, топ и шорты: образ почти целиком, улыбка
    ('work/r47/photo/p5.jpg', 'leather', (378, 0, 1134, 2016)),  # кожаная куртка с мехом, красный шарф, розы, улыбка
]
WARM8 = 'colortemperature=temperature=5600:mix=0.5,eq=gamma=1.04:saturation=1.04'  # день 8
# кадры из видео (спокойное лицо, губы сомкнуты; проверено по кадрам 01.12): (файл, имя, время, crop, цвет)
STILLS = [
    ('work/r46/take/t4.mp4', 'fur', 34.1, 'crop=731:1300:228:407', CAR),                # синяя шуба (обложка 2 дня 10)
    ('work/r44/take/t2.mov', 'coat', 46.6, 'crop=810:1440:78:480', WARM8),               # чёрное пальто с меховым воротником (обложка дня 8)
    ('work/r48/take/t4.mp4', 'shirt', 0.6, 'crop=880:1564:200:92', NEUTRAL),             # белая рубашка, красный топ (обложка 3 дня 12)
]
CLIPS = []


def main():
    os.makedirs('public/r49', exist_ok=True)
    for f, n, c in PHOTOS:
        cr = f'crop={c[2]}:{c[3]}:{c[0]}:{c[1]},' if c else ''
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-vf',
                        f'{cr}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{PHOTO}', '-q:v', '2',
                        f'public/r49/{n}.jpg'], check=True)
    for f, n, t, crop, g in STILLS:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', f, '-frames:v', '1', '-vf',
                        f'scale=in_range=full:out_range=full,{crop},scale=1080:1920:flags=lanczos,{g}', '-q:v', '2',
                        f'public/r49/{n}.jpg'], check=True)
    for f, n, ss, d, crop, g in CLIPS:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', f, '-an', '-vf',
                        f'scale=in_range=full:out_range=full,{crop},scale=1080:1920:flags=lanczos,{g},'
                        f'scale=in_range=full:out_range=tv,format=yuv420p,fps=30',
                        '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-map_metadata', '-1', f'public/r49/{n}.mp4'], check=True)
    print('фото', len(PHOTOS), 'кадров', len(STILLS))


if __name__ == '__main__':
    main()
