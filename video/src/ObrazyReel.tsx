import React from 'react';
import {AbsoluteFill, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {RED} from './SerijaReel';
import {useMontserrat} from './WordCaptions';

// Рилс 49 (челлендж Лилии, день 13, с 01.12): серия «Показываю свои образы в 42, пока не стану популярной. День N».
// Без речи, музыку Катя ставит в Instagram. Один стиль на всю серию: хук белым Montserrat и красная плашка «День N».
// День 1: лукбук из готовых кадров (по образу на 1,4 с). День 2 «леди» и День 3 «спортсменка» (ответ на вопрос из описания Дня 1):
// фото Кати с движением камеры от детали к образу целиком и видео прогулки (tools/prepare_r49.py).

const FONT = 'Montserrat, "Noto Color Emoji", sans-serif';
const GLOW = '0 2px 10px rgba(0,0,0,0.7), 0 0 3px rgba(0,0,0,0.85), 0 0 28px rgba(0,0,0,0.4)';
type Shot = {src: string; len: number; vid?: boolean; z?: [number, number]; o?: [string, string]; compact?: boolean};
// compact: только плашка «День N» в углу (в коридоре образ на весь кадр: голова у самого верха, клёш до пола)
// z: приближение в начале и в конце; o: точка приближения в начале и в конце (деталь -> образ целиком)
const DAYS: Record<number, {shots: Shot[]; top: number; tag?: string}> = {
  1: {top: 1180, shots: [
    {src: 'r49/fur.jpg', len: 42}, {src: 'r49/coat.jpg', len: 42}, {src: 'r49/shirt.jpg', len: 42},
    {src: 'r49/leather.jpg', len: 42, o: ['70% 40%', '70% 40%']}, {src: 'r49/tulips.jpg', len: 78}]},
  2: {top: 50, tag: 'леди 👠', shots: [
    {src: 'r49/street.jpg', len: 120, z: [1.7, 1.0], o: ['45% 92%', '45% 55%']},
    {src: 'r49/hall.jpg', len: 135, z: [1.6, 1.0], o: ['50% 25%', '50% 55%'], compact: true}]},
  3: {top: 50, tag: 'спортсменка 👟', shots: [
    {src: 'r49/dog.mp4', len: 72, vid: true, z: [1.0, 1.06]},
    {src: 'r49/gym.jpg', len: 150, z: [1.5, 1.0], o: ['50% 30%', '50% 55%']}]},
};
export const obrazyFrames = (day: number) => DAYS[day].shots.reduce((s, x) => s + x.len, 0);
export const OBRAZY_FRAMES = obrazyFrames(1);

const ShotView: React.FC<Shot> = ({src, len, vid, z = [1.08, 1.0], o = ['50% 35%', '50% 35%']}) => {
  const f = useCurrentFrame();
  const t = interpolate(f, [0, len], [0, 1], {extrapolateRight: 'clamp'});
  const ease = 1 - Math.pow(1 - t, 2);
  const sc = z[0] + (z[1] - z[0]) * ease;
  const pop = interpolate(f, [0, 4], [1.04, 1], {extrapolateRight: 'clamp'}); // толчок на смене кадра (под бит)
  const [ax, ay] = o[0].split(' ').map(parseFloat);
  const [bx, by] = o[1].split(' ').map(parseFloat);
  const style: React.CSSProperties = {width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${(sc * pop).toFixed(4)})`,
    transformOrigin: `${ax + (bx - ax) * ease}% ${ay + (by - ay) * ease}%`};
  return vid ? <OffthreadVideo src={staticFile(src)} muted style={style} /> : <Img src={staticFile(src)} style={style} />;
};

export const ObrazyReel: React.FC<{day?: number}> = ({day = 1}) => {
  useMontserrat();
  const d = DAYS[day];
  const f = useCurrentFrame();
  let acc = 0;
  const cur = d.shots.find((s) => (acc += s.len) > f) ?? d.shots[d.shots.length - 1];
  const textTop = d.top;
  let at = 0;
  const top = textTop < 900;
  return (
    <AbsoluteFill style={{backgroundColor: '#000', overflow: 'hidden'}}>
      {d.shots.map((s, i) => {
        const from = at;
        at += s.len;
        return (
          <Sequence key={i} from={from} durationInFrames={s.len}>
            <ShotView {...s} />
          </Sequence>
        );
      })}
      {cur.compact ? null : <AbsoluteFill style={{background: top ? 'linear-gradient(180deg, rgba(0,0,0,0.42) 0%, rgba(0,0,0,0.28) 18%, rgba(0,0,0,0) 32%)'
        : 'linear-gradient(180deg, rgba(0,0,0,0) 48%, rgba(0,0,0,0.38) 64%, rgba(0,0,0,0.38) 82%, rgba(0,0,0,0.1) 100%)'}} />}
      {cur.compact ? (
        <div style={{position: 'absolute', top: 80, left: 50, fontFamily: FONT, fontWeight: 800, color: '#fff'}}>
          <span style={{display: 'inline-block', background: RED, fontSize: 64, lineHeight: 1.1, padding: '6px 26px', borderRadius: 16}}>День {day}</span>
        </div>
      ) : (
      <div style={{position: 'absolute', top: textTop, left: 70, right: 70, textAlign: 'center', fontFamily: FONT, fontWeight: 800, color: '#fff', textShadow: GLOW}}>
        <div style={{fontSize: 56, lineHeight: 1.18, textWrap: 'balance'} as React.CSSProperties}>Показываю свои образы в 42, пока не стану популярной</div>
        <div style={{marginTop: 26}}>
          <span style={{display: 'inline-block', background: RED, fontSize: 84, lineHeight: 1.1, padding: '8px 34px', borderRadius: 18, textShadow: 'none', verticalAlign: 'middle'}}>День {day}</span>
          {d.tag ? <span style={{marginLeft: 22, fontSize: 48, verticalAlign: 'middle'}}>{d.tag}</span> : null}
        </div>
      </div>
      )}
    </AbsoluteFill>
  );
};
