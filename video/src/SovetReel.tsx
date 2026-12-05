import React from 'react';
import {AbsoluteFill, interpolate, OffthreadVideo, staticFile, useCurrentFrame} from 'remotion';
import {useInter400} from './EsliByReel';

// Рилс 51 (05.12, идея Кати по примеру «Не приходите ко мне за спокойным и взвешенным советом...»): Катя идёт, сверху
// текст белым на чёрных скруглённых плашках, как в примере (шрифт Inter 400, OFL). Текст свой, под Катю (не копия примера).
// Видео: версия 1-3 прогулка в ТЦ лицом к камере (work/r49/new3/m1.mp4), версия 4 со спины (Катя 05.12, work/r51/take/back.mov:
// 0,4-4,4 с и 25,3-27,35 с, в конце оборачивается; дальше в кадр входит прохожий, обрезано). Без звука: трендовую музыку Катя ставит в Instagram.

export const SOVET_FRAMES = 186;  // версия 5 (Катя: «больше нравится, где я не поворачиваюсь»): один кусок со спины 0,4-6,6 с;  // версия 4: видео со спины (Катя 05.12), 4 с + 2 с; было 240 для ТЦ лицом
export const SOVET_TEXT = 'Не приходите ко мне за спокойным и взвешенным советом. Я за развод, блокировку родственников, сожжённые мосты, исчезновение по-английски и, иногда, немножко хаоса 😏';  // Катя 05.12: «текст, близкий к тексту чужого рилса» (концовка своя: «хаоса» вместо «криминала»)

export const SovetReel: React.FC<{text?: string}> = ({text = SOVET_TEXT}) => {
  useInter400();
  const f = useCurrentFrame();
  const sc = interpolate(f, [0, SOVET_FRAMES], [1.0, 1.04]);
  // в конце Катя оборачивается к камере: текст плавно уходит, чтобы не закрыть лицо
  const ta = 1;  // версия 5: Катя не оборачивается, текст до конца
  return (
    <AbsoluteFill style={{backgroundColor: '#000', overflow: 'hidden'}}>
      <OffthreadVideo src={staticFile('r51/back.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${sc.toFixed(4)})`}} />
      <div style={{position: 'absolute', top: 90, left: 60, right: 60, opacity: ta, textAlign: 'center', fontFamily: 'Inter, "Noto Color Emoji", sans-serif',
        fontWeight: 400, fontSize: 44, lineHeight: 1.42, color: '#fff'}}>  {/* текст над головой: не закрывает лицо */}
        <span style={{background: 'rgba(0,0,0,0.92)', padding: '6px 22px', borderRadius: 18, boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone'} as React.CSSProperties}>
          {text}
        </span>
      </div>
    </AbsoluteFill>
  );
};
