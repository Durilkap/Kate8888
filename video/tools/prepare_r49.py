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
# Дни 2 и 3 (Катя 01.12 прислала: фото на улице, фото в коридоре, фото в студии, видео прогулки с собакой)
# день 2 «леди»: улица (кожаная куртка с мехом, юбка, бордовые сапоги) и коридор (горчичный лонгслив, чёрные клёш)
# день 3 «спортсменка»: студия (присед, красные легинсы) и прогулка с собакой
# закрыто: номер машины и стенд у подъезда (pixel), в студии срезаны зеркало с фотографом, вывески за окном и коврик с названием студии
NEW = 'work/r49/new'
NEW_PHOTOS = [
    ('p_street.jpg', 'street', (485, 640, 720, 1280), [(1150, 1130, 70, 30), (548, 915, 70, 75)]),
    ('p_hall.jpg', 'hall', (200, 0, 1440, 2560), []),
    ('p_gym.png', 'gym', (245, 350, 596, 1060), []),  # сверху зеркало без лица фотографа
]
NEW_CLIPS = [('v1.mp4', 'dog', 0.2, 2.4, 'crop=620:1102:100:0')]  # первые 2 с: идёт к камере; слева за кадром прохожий


# День 1, версия 2 (Катя 01.12 о версии 1 и Днях 2-3: «Мне не нравятся. Какие то короткие и непонятные»; это один рилс,
# не серия на несколько дней): прислала 10 файлов. Образы целиком в движении, по 2,4-3 с, мягкое приближение, без деталей-зумов.
# Не берём: g4 (старый рилс с чужими надписями и мужчиной на фоне), g5 (коридор с сумками), g8 и g10 (стоит боком, лицо не в камеру).
NEW2 = 'work/r49/new2'
SOFT = 'colorbalance=rm=-0.03:bm=0.03:rh=-0.02:bh=0.02,eq=contrast=1.05:saturation=1.0'  # чуть меньше жёлтого (Катя 30.11 про желтизну)
V2_CLIPS = [  # (файл, имя, начало, длительность): лицо и образ целиком, проверено по кадрам
    # версия 5 (куратор 01.12: «лучше ролик в движении, каждый кадр длиннее, без фото, текст высоко»): только видео по 3-4 с
    ('g9.mp4', 'v2_ruffle', 2.0, 4.0),   # блузка с воланами, чёрная юбка, бордовые сапоги
    ('g7.mp4', 'v2_denim', 0.5, 4.0),    # голубая рубашка, белые шорты, ремень
    ('g6.mp4', 'v2_knit', 11.4, 3.6),    # белое вязаное платье
    ('g5.mp4', 'v2_cream', 4.8, 3.2),    # светлая куртка, чёрные легинсы (коридор)
    ('g3.mp4', 'v2_red', 11.8, 3.8),     # красный топ, чёрная юбка, взмах волосами
]
V2_DOG = ('work/r49/new/v1.mp4', 'v2_dog', 0.0, 3.0, 'crop=620:1102:100:0')  # прогулка с собакой, прохожий слева срезан
# Катя 01.12 прислала видео: идёт по ТЦ в горчичном лонгсливе (720x1280, 23 с); берём 5,4-9,4 с, где идёт к камере крупнее
V2_MALL = ('work/r49/new3/m1.mp4', 'v2_mall', 5.4, 4.0)
# Катя 01.12 прислала видео к фото у зеркала (бежевый топ, белая плиссе, красные туфли): идёт к зеркалу, 0,2-4,2 с
V2_PLEAT = ('work/r49/new3/m2.mp4', 'v2_pleatv', 0.2, 4.0)
# Катя 01.12 (кадр с феном не нравится) прислала ещё 5 видео в красном топе: везде фен или кривляние; без фена и со спокойным
# лицом только 115,6-118,6 с в n1 (руки в волосах, губы сомкнуты)
V2_RED2 = ('work/r49/new4/n1.mp4', 'v2_red2', 115.6, 3.0)
# Катя: «поищи более удачный кадр с феном, где я танцую»: n4 21,4-24,4 с, фен над головой, улыбка, губы сомкнуты
V2_RED3 = ('work/r49/new4/n4.mp4', 'v2_red3', 21.4, 3.0)
V2_PHOTOS = [  # (файл, имя, crop x, y, w, h)
    ('g1.jpg', 'v2_pleat', (90, 0, 864, 1537)),      # бежевый топ, белая плиссе, красные туфли
    ('g2.jpg', 'v2_park', (512, 0, 4536, 8064)),     # комбинезон в принт, прогулка в парке (со спины)
]
# Катя 01.12: «Можешь ещё эти добавить»: два фото в том же образе (горчичный лонгслив, клёш, платок), коридор с собакой.
# Идут подряд с фото со спины (hall), как стоп-моушен: спина, поворот, шаг. Полка с флаконом справа срезана.
V2_HALL = [('work/r49/new5/pose.jpg', 'v2_pose', (112, 0, 1440, 2560)), ('work/r49/new5/walk.jpg', 'v2_walk', (304, 0, 1440, 2560))]
# проверка 01.12: в парке у правого края рекламный щит с телефоном и машина вдалеке: закрываем пикселями (x, y, w, h в исходнике)
V2_HIDE = {'g2.jpg': [(4430, 2290, 430, 250), (4300, 2620, 260, 180)]}


def v2():
    for f, n, ss, d in V2_CLIPS:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', f'{NEW2}/{f}', '-an', '-vf',
                        f'scale=in_range=full:out_range=full,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{SOFT},'
                        'scale=in_range=full:out_range=tv,format=yuv420p,fps=30',
                        '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-map_metadata', '-1', f'public/r49/{n}.mp4'], check=True)
    for f, n, ss, d in (V2_RED2, V2_RED3):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', f, '-an', '-vf',
                        f'scale=1080:1920:flags=lanczos,{SOFT},format=yuv420p,fps=30',
                        '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-map_metadata', '-1', f'public/r49/{n}.mp4'], check=True)
    f, n, ss, d = V2_PLEAT
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', f, '-an', '-vf',
                    f'scale=in_range=full:out_range=full,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{SOFT},'
                    'scale=in_range=full:out_range=tv,format=yuv420p,fps=30',
                    '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-map_metadata', '-1', f'public/r49/{n}.mp4'], check=True)
    f, n, ss, d = V2_MALL
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', f, '-an', '-vf',
                    f'crop=480:853:120:190,scale=1080:1920:flags=lanczos,{SOFT},format=yuv420p,fps=30',  # ближе: камера далеко
                    '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-map_metadata', '-1', f'public/r49/{n}.mp4'], check=True)
    f, n, ss, d, crop = V2_DOG
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', f, '-an', '-vf',
                    f'{crop},scale=1080:1920:flags=lanczos,{SOFT},format=yuv420p,fps=30',
                    '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-map_metadata', '-1', f'public/r49/{n}.mp4'], check=True)
    for src, n, (x, y, w, h) in V2_HALL:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,{SOFT}',
                        '-q:v', '2', f'public/r49/{n}.jpg'], check=True)
    for f, n, (x, y, w, h) in V2_PHOTOS:
        src = f'{NEW2}/{f}'
        if f in V2_HIDE:
            from PIL import Image
            im = Image.open(src).convert('RGB')
            for bx, by, bw, bh in V2_HIDE[f]:
                reg = im.crop((bx, by, bx + bw, by + bh))
                reg = reg.resize((max(1, bw // 24), max(1, bh // 24)), Image.BILINEAR).resize((bw, bh), Image.NEAREST)
                im.paste(reg, (bx, by))
            src = f'{NEW2}/{f}.hidden.jpg'
            im.save(src, quality=95)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf',
                        f'crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,{SOFT}', '-q:v', '2', f'public/r49/{n}.jpg'], check=True)
    for n in ('street', 'hall'):  # уже подготовлены (номер машины и стенд закрыты), только цвет в общий тон
        pass


def main():
    import sys
    if '--v2' in sys.argv:
        return v2()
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
    for f, n, (x, y, w, h), boxes in NEW_PHOTOS:
        pix = ''.join(f"[b{i}]" for i in range(len(boxes)))
        if boxes:
            fc = '[0:v]split=' + str(len(boxes) + 1) + '[base]' + ''.join(f'[s{i}]' for i in range(len(boxes))) + ';'
            for i, (bx, by, bw, bh) in enumerate(boxes):
                fc += f'[s{i}]crop={bw}:{bh}:{bx}:{by},scale={max(2, bw // 10)}:{max(2, bh // 10)},scale={bw}:{bh}:flags=neighbor,gblur=sigma=3[b{i}];'
            last = 'base'
            for i, (bx, by, bw, bh) in enumerate(boxes):
                fc += f'[{last}][b{i}]overlay={bx}:{by}[o{i}];'
                last = f'o{i}'
            fc += f'[{last}]crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,{PHOTO}[out]'
            args = ['-filter_complex', fc, '-map', '[out]']
        else:
            args = ['-vf', f'crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,{PHOTO}']
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{NEW}/{f}'] + args + ['-q:v', '2', f'public/r49/{n}.jpg'], check=True)
    for f, n, ss, d, crop in NEW_CLIPS:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', f'{NEW}/{f}', '-an', '-vf',
                        f'{crop},scale=1080:1920:flags=lanczos,{PHOTO},format=yuv420p,fps=30',
                        '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-map_metadata', '-1', f'public/r49/{n}.mp4'], check=True)
    print('фото', len(PHOTOS), 'кадров', len(STILLS), 'новых фото', len(NEW_PHOTOS), 'видео', len(NEW_CLIPS))


if __name__ == '__main__':
    main()
