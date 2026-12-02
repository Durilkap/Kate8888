import React from 'react';
import {AbsoluteFill, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {RED} from './SerijaReel';
import {useMontserrat} from './WordCaptions';

// Рилс 50 (челлендж Лилии, день 14 «Влог», 02.12): «Работаю 5/2, но успеваю всё. Один мой день».
// Быстрые кадры 2,5-3 с, на каждом время и подпись действия (время ставит Катя: только её правда), хук сверху первые 3 с.
// Без речи: трендовую музыку Катя ставит в Instagram. Кадры: tools/prepare_r50.py.

const FONT = 'Montserrat, "Noto Color Emoji", sans-serif';
const GLOW = '0 2px 10px rgba(0,0,0,0.7), 0 0 3px rgba(0,0,0,0.85), 0 0 26px rgba(0,0,0,0.4)';
export const VLOG_HOOK = 'Работаю 5/2, но успеваю всё. Один мой день';
type Shot = {src: string; len: number; vid?: boolean; time: string; label: string; o?: string; pan?: boolean};
// pan: фото шире кадра, камера медленно едет слева направо (собака, я, коты)
// time: пусто, пока Катя не назовёт своё время
export const VLOG_SHOTS: Shot[] = [
  {src: 'r50/bed.jpg', len: 96, time: '', label: 'Подъём. Ещё 5 минут 😴', pan: true},  // Катя 02.12: фото в кровати с собакой и котами в самое начало
  {src: 'r50/mat.mp4', len: 72, vid: true, time: '', label: 'Аппликатор'},
  {src: 'r50/face.mp4', len: 84, vid: true, time: '', label: 'Массаж лица'},
  {src: 'r50/dog.mp4', len: 78, vid: true, time: '', label: 'Прогулка с собакой'},
  {src: 'r50/suit.mp4', len: 84, vid: true, time: '', label: 'Собираюсь'},
  {src: 'r50/fur.mp4', len: 72, vid: true, time: '', label: 'Шуба, и я готова'},
  {src: 'r50/office.mp4', len: 84, vid: true, time: '', label: 'Работа'},
  {src: 'r50/gym.jpg', len: 84, time: '', label: 'Тренировка', o: '50% 60%'},  // Катя: на тренировку только ягодицы (присед), планку убрала
  {src: 'r50/roses.mp4', len: 36, vid: true, time: '', label: 'Цветы без повода 🌹'},
  {src: 'r50/evening.jpg', len: 84, time: '', label: 'Вечер дома. И да, я всё успеваю 😏', o: '50% 40%'},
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
