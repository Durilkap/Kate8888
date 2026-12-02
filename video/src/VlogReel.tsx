import React from 'react';
import {AbsoluteFill, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {RED} from './SerijaReel';
import {useMontserrat} from './WordCaptions';

// Рилс 50 (челлендж Лилии, день 14 «Влог», 02.12): «Работаю 5/2, но успеваю всё. Один мой день».
// Быстрые кадры 2,5-3 с, на каждом время и подпись действия (время ставит Катя: только её правда), хук сверху первые 3 с.
// Без речи: трендовую музыку Катя ставит в Instagram. Кадры: tools/prepare_r50.py.

const FONT = 'Montserrat, "Noto Color Emoji", sans-serif';
const GLOW = '0 2px 10px rgba(0,0,0,0.7), 0 0 3px rgba(0,0,0,0.85), 0 0 26px rgba(0,0,0,0.4)';
export const VLOG_HOOK = 'Работаю 5/2, но успеваю всё без спешки. Один мой день';  // Катя 02.12: «Добавь: успеваю всё без спешки»
type Shot = {src: string; len: number; vid?: boolean; time: string; label: string; o?: string; pan?: boolean};
// pan: фото шире кадра, камера медленно едет слева направо (собака, я, коты)
// time: пусто, пока Катя не назовёт своё время
// время: Катя 02.12 («Подъём в 6:30, в 6:40 стакан воды и завтрак, в 7 массаж лица, в 7:20 занимаюсь на кубиках и отдаю
// напряжение полу, в 7:40 разворачиваю своё пространство намерений на день, в 8 одеваюсь, тренировка в обеденный перерыв в 12»).
// 6:40 (вода и завтрак) ждёт видео; прогулка, работа, цветы и вечер без времени (Катя не назвала)
// Катя 02.12: жёлтый лонг в конце убрать, добавить ужин; на полу длиннее (на спине и на животе, сюда же упражнения для лица
// на кубиках); массаж лица из самого конца; прогулку с собакой после работы; вода и завтрак 6:40 (прислала видео)
export const VLOG_SHOTS: Shot[] = [
  {src: 'r50/bed.jpg', len: 96, time: '6:30', label: 'Подъём. Ещё 5 минут 😴', pan: true},
  {src: 'r50/morning.mp4', len: 141, vid: true, time: '6:40', label: 'Стакан воды и завтрак'},
  {src: 'r50/face.mp4', len: 84, vid: true, time: '7:00', label: 'Массаж лица'},
  {src: 'r50/wake.mp4', len: 150, vid: true, time: '7:20', label: 'Отдаю напряжение полу'},
  {src: 'r50/cubes.mp4', len: 45, vid: true, time: '7:20', label: 'Упражнения для лица на кубиках'},
  {src: 'r50/mat.mp4', len: 90, vid: true, time: '7:40', label: 'Разворачиваю своё пространство намерений на день'},
  {src: 'r50/suit.mp4', len: 54, vid: true, time: '8:00', label: 'Одеваюсь'},
  {src: 'r50/fur.mp4', len: 102, vid: true, time: '', label: 'Шуба, и я готова'},
  {src: 'r50/office.mp4', len: 84, vid: true, time: '', label: 'Работа'},
  {src: 'r50/gym.jpg', len: 84, time: '12:00', label: 'Тренировка в обеденный перерыв', o: '50% 60%'},
  {src: 'r50/walk.mp4', len: 123, vid: true, time: '', label: 'После работы: прогулка с собакой'},
  // Катя: «Вечер с собакой и кошками: замени». Горчичный лонг сюда не ставим (Катя раньше: «жёлтый лонг убери в конце»): кадр убран, ждём замену
  {src: 'r50/roses.mp4', len: 36, vid: true, time: '', label: 'Цветы без повода 🌹'},
  {src: 'r50/dinner.jpg', len: 90, time: '', label: 'Ужин. И да, я всё успеваю без спешки 😏', o: '50% 50%'},
];
export const VLOG_FRAMES = VLOG_SHOTS.reduce((s, x) => s + x.len, 0);
const HOOK_TO = 84;

const ShotView: React.FC<Shot> = ({src, len, vid, o = '50% 40%', pan}) => {
  const f = useCurrentFrame();
  const sc = interpolate(f, [0, len], [1.0, 1.05]);
  const pop = interpolate(f, [0, 4], [1.04, 1], {extrapolateRight: 'clamp'});
  const px = interpolate(f, [0, len], [0, 100]);
  const style: React.CSSProperties = pan
    ? {width: '100%', height: '100%', objectFit: 'cover', objectPosition: `${px.toFixed(2)}% 50%`}
    : {width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${(sc * pop).toFixed(4)})`, transformOrigin: o};
  return vid ? <OffthreadVideo src={staticFile(src)} muted style={style} /> : <Img src={staticFile(src)} style={style} />;
};

const Label: React.FC<{time: string; label: string}> = ({time, label}) => {
  const f = useCurrentFrame();
  const a = interpolate(f, [0, 5], [0, 1], {extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', top: 1360, left: 60, right: 60, textAlign: 'center', fontFamily: FONT, fontWeight: 800, color: '#fff',
      textShadow: GLOW, opacity: a, transform: `translateY(${(1 - a) * 14}px)`}}>
      {time ? <div style={{display: 'inline-block', background: RED, fontSize: 64, lineHeight: 1.1, padding: '6px 26px', borderRadius: 16, textShadow: 'none', marginBottom: 16}}>{time}</div> : null}
      <div style={{fontSize: 58, lineHeight: 1.16, textWrap: 'balance'} as React.CSSProperties}>{label}</div>
    </div>
  );
};

export const VlogReel: React.FC = () => {
  useMontserrat();
  const f = useCurrentFrame();
  const hookA = interpolate(f, [HOOK_TO - 8, HOOK_TO], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  let at = 0;
  return (
    <AbsoluteFill style={{backgroundColor: '#000', overflow: 'hidden'}}>
      {VLOG_SHOTS.map((s, i) => {
        const from = at;
        at += s.len;
        return (
          <Sequence key={i} from={from} durationInFrames={s.len}>
            <ShotView {...s} />
            <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.35) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 62%, rgba(0,0,0,0.35) 78%, rgba(0,0,0,0.2) 100%)'}} />
            <Label time={s.time} label={s.label} />
          </Sequence>
        );
      })}
      {hookA > 0 ? (
        <div style={{position: 'absolute', top: 110, left: 60, right: 60, textAlign: 'center', fontFamily: FONT, fontWeight: 800, fontSize: 66, lineHeight: 1.14,
          color: '#fff', textShadow: GLOW, opacity: hookA, textWrap: 'balance'} as React.CSSProperties}>
          {VLOG_HOOK}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
