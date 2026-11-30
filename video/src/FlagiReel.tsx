import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {RED} from './SerijaReel';
import {useMontserrat, WordCaptions} from './WordCaptions';
import {FLAGI_CARDS, FLAGI_CUTS, FLAGI_FRAMES, FLAGI_HEADTOP, FLAGI_JUMPS, FLAGI_CTA, FLAGI_SCREEN} from './FlagiCards';

// Рилс 48 (челлендж Лилии, день 12, 30.11): «Удалю это видео через 24 часа ⏳», бонус ФЛАГИ.
// Два дубля (t2 ближе, t4 с красным топом) чередуются по блокам речи, паузы вырезаны (tools/prepare_r48.py).
// Вверху у головы: хук весь первый блок (внизу его не дублируем, куратор 26.11), в конце призыв «Пиши ФЛАГИ»;
// внизу титры по словам (tools/cards_r48.py). Запись экрана вставляется после «Смотрите, проверила на примере».

export {FLAGI_FRAMES};
const GLOW = '0 2px 10px rgba(0,0,0,0.7), 0 0 3px rgba(0,0,0,0.85), 0 0 28px rgba(0,0,0,0.45)';
const FONT = 'Montserrat, "Noto Color Emoji", sans-serif';
export const FLAGI_HOOK = 'Удалю это видео через 24 часа ⏳';
const CTA = 'Пиши ФЛАГИ в комментариях 👇 Только 24 часа ⏳';
const ALT = 0.06;
// хук держим весь первый блок

export const FlagiReel: React.FC = () => {
  const ready = useMontserrat();
  const f = useCurrentFrame();
  let i = 0;
  while (i < FLAGI_CUTS.length - 2 && f >= FLAGI_CUTS[i + 1]) i++;
  const punch = i === 0 ? 0 : interpolate(f, [FLAGI_CUTS[i], FLAGI_CUTS[i] + 5], [0.035, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const push = interpolate(f, [FLAGI_CUTS[i], FLAGI_CUTS[i + 1]], [0, 0.02], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const alt = FLAGI_JUMPS.filter((j) => j > FLAGI_CUTS[i] && j <= f).length % 2 === 1 ? ALT : 0;
  // запись экрана поверх голоса (Катя 30.11: без паузы): подпись «пример», титры ниже, чтобы не закрывать ответ
  const inScreen = f >= FLAGI_SCREEN[0] && f < FLAGI_SCREEN[1];
  const sc = inScreen ? 1 : 1 + push + punch + alt;
  // текст над головой с зазором (куратор 26.11: не на лбу), по самому крупному плану блока
  const textBottom = 768 + (FLAGI_HEADTOP[i] - 768) * (1.02 + ALT) - 26;
  const HOOK_TO = FLAGI_CUTS[1];
  const hookA = interpolate(f, [HOOK_TO - 6, HOOK_TO], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const qA = interpolate(f, [FLAGI_CTA - 2, FLAGI_CTA + 6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.back(1.5))});
  const head = f < HOOK_TO ? {text: FLAGI_HOOK, a: hookA, size: 64} : f >= FLAGI_CTA - 2 ? {text: CTA, a: qA, size: 56} : null;
  return (
    <AbsoluteFill style={{backgroundColor: '#000', overflow: 'hidden'}}>
      <OffthreadVideo src={staticFile('r48/talk.mp4')} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${sc.toFixed(4)})`, transformOrigin: '50% 40%'}} />
      <Sequence from={FLAGI_SCREEN[0]} durationInFrames={FLAGI_SCREEN[1] - FLAGI_SCREEN[0]}>
        <OffthreadVideo src={staticFile('r48/screen.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </Sequence>
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.3) 0%, rgba(0,0,0,0) 20%, rgba(0,0,0,0) 60%, rgba(0,0,0,0.22) 80%, rgba(0,0,0,0.05) 100%)'}} />
      {head && !inScreen ? (
        <div style={{position: 'absolute', top: textBottom, left: 50, right: 50, transform: `translateY(-100%) scale(${(0.9 + 0.1 * Math.min(1, head.a)).toFixed(3)})`, transformOrigin: '50% 100%',
          opacity: Math.min(1, head.a * 1.5), textAlign: 'center', fontFamily: FONT, fontWeight: 800, color: '#fff', textShadow: GLOW,
          fontSize: head.size, lineHeight: 1.15, textWrap: 'balance'} as React.CSSProperties}>
          {head.text === FLAGI_HOOK ? (<>Удалю это видео<br />через 24 часа ⏳</>) : (<>Пиши <span style={{background: RED, padding: '0 14px', borderRadius: 12}}>ФЛАГИ</span> в комментариях 👇<br />Только 24 часа ⏳</>)}
        </div>
      ) : null}
      {inScreen ? (
        <div style={{position: 'absolute', top: 70, left: 0, right: 0, textAlign: 'center'}}>
          <span style={{display: 'inline-block', background: 'rgba(20,20,20,0.82)', color: '#fff', fontFamily: FONT, fontWeight: 800, fontSize: 40, lineHeight: 1.2,
            padding: '14px 30px', borderRadius: 40}}>
            Пример: <span style={{color: '#ff6b6b'}}>переписка придуманная</span>
          </span>
        </div>
      ) : null}
      {inScreen ? (
        <div style={{position: 'absolute', left: 0, right: 0, top: 1580, bottom: 0, background: 'linear-gradient(180deg, rgba(0,0,0,0) 0%, rgba(0,0,0,0.62) 22%, rgba(0,0,0,0.7) 100%)'}} />
      ) : null}
      <WordCaptions cards={FLAGI_CARDS} total={FLAGI_FRAMES} ready={ready} accent={RED} plate top={inScreen ? 1660 : 1330} size={60} />
    </AbsoluteFill>
  );
};

// обложка: кадр из паузы (губы сомкнуты, взгляд в камеру), хук на рубашке в зоне, видной в сетке профиля (3:4)
export const FlagiCover: React.FC<{img?: string}> = ({img = 'r48/cover.jpg'}) => {
  useMontserrat();
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <Img src={staticFile(img)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0) 50%, rgba(0,0,0,0.42) 72%, rgba(0,0,0,0.3) 100%)'}} />
      <div style={{position: 'absolute', top: 1150, left: 60, right: 60, textAlign: 'center', fontFamily: FONT, fontWeight: 800, color: '#fff', textShadow: GLOW}}>
        <div style={{fontSize: 74, lineHeight: 1.12}}>Удалю это видео<br />через 24 часа ⏳</div>
        <div style={{marginTop: 22}}>
          <span style={{display: 'inline-block', background: RED, fontSize: 46, lineHeight: 1.2, padding: '10px 26px', borderRadius: 16}}>Красные флаги в его переписке</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};
