import React from 'react';
import {AbsoluteFill, Img, interpolate, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {RED} from './SerijaReel';
import {useMontserrat} from './WordCaptions';

// Рилс 49 (челлендж Лилии, день 13, 01.12): «Показываю свои образы в 42, пока не стану популярной. День 1».
// Лукбук без речи (Катя: «сделай из тех фото и видео, которые у тебя есть»): образ на каждые 1,4 с, в конце образ целиком.
// Один стиль на всю серию: красная плашка «День N» и хук белым Montserrat по центру ниже лица. Музыку Катя ставит в Instagram.

const FONT = 'Montserrat, "Noto Color Emoji", sans-serif';
const GLOW = '0 2px 10px rgba(0,0,0,0.7), 0 0 3px rgba(0,0,0,0.85), 0 0 28px rgba(0,0,0,0.4)';
export const OBRAZY_DAY = 1;
const SHOTS: {src: string; len: number; origin?: string}[] = [
  {src: 'r49/fur.jpg', len: 42},
  {src: 'r49/coat.jpg', len: 42},
  {src: 'r49/shirt.jpg', len: 42},
  {src: 'r49/leather.jpg', len: 42, origin: '70% 40%'},
  {src: 'r49/tulips.jpg', len: 78},
];
export const OBRAZY_FRAMES = SHOTS.reduce((s, x) => s + x.len, 0);

const Shot: React.FC<{src: string; len: number; origin?: string}> = ({src, len, origin}) => {
  const f = useCurrentFrame();
  const sc = interpolate(f, [0, len], [1.08, 1.0]); // мягкий отъезд камеры, чтобы фото жили
  const pop = interpolate(f, [0, 4], [1.04, 1], {extrapolateRight: 'clamp'}); // толчок на смене кадра (под бит)
  return <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${(sc * pop).toFixed(4)})`, transformOrigin: origin ?? '50% 35%'}} />;
};

export const ObrazyReel: React.FC<{day?: number}> = ({day = OBRAZY_DAY}) => {
  useMontserrat();
  let at = 0;
  return (
    <AbsoluteFill style={{backgroundColor: '#000', overflow: 'hidden'}}>
      {SHOTS.map((s, i) => {
        const from = at;
        at += s.len;
        return (
          <Sequence key={i} from={from} durationInFrames={s.len}>
            <Shot {...s} />
          </Sequence>
        );
      })}
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0) 48%, rgba(0,0,0,0.38) 64%, rgba(0,0,0,0.38) 82%, rgba(0,0,0,0.1) 100%)'}} />
      <div style={{position: 'absolute', top: 1180, left: 70, right: 70, textAlign: 'center', fontFamily: FONT, fontWeight: 800, color: '#fff', textShadow: GLOW}}>
        <div style={{fontSize: 56, lineHeight: 1.18, textWrap: 'balance'} as React.CSSProperties}>Показываю свои образы в 42, пока не стану популярной</div>
        <div style={{marginTop: 26}}>
          <span style={{display: 'inline-block', background: RED, fontSize: 84, lineHeight: 1.1, padding: '8px 34px', borderRadius: 18, textShadow: 'none'}}>День {day}</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};
