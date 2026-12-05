import React from 'react';
import {AbsoluteFill, interpolate, OffthreadVideo, staticFile, useCurrentFrame} from 'remotion';
import {useInter400} from './EsliByReel';

// Рилс 51 (05.12, идея Кати по примеру «Не приходите ко мне за спокойным и взвешенным советом...»): Катя идёт, сверху
// текст белым на чёрных скруглённых плашках, как в примере (шрифт Inter 400, OFL). Текст свой, под Катю (не копия примера).
// Видео: прогулка в ТЦ в горчичном лонге (work/r49/new3/m1.mp4). Без звука: трендовую музыку Катя ставит в Instagram.

export const SOVET_FRAMES = 240;  // 8 с: дальше голова уходит под текст
export const SOVET_TEXT = 'Не приходите ко мне за спокойным советом. Я за блокировку токсичных, уход по-английски, «нет» без объяснений и, иногда, «а вы кто вообще?» 😏';  // Катя 05.12: «ещё жёстче», «не про мужчину, а про всех людей»

export const SovetReel: React.FC<{text?: string}> = ({text = SOVET_TEXT}) => {
  useInter400();
  const f = useCurrentFrame();
  const sc = interpolate(f, [0, SOVET_FRAMES], [1.0, 1.06]);
  return (
    <AbsoluteFill style={{backgroundColor: '#000', overflow: 'hidden'}}>
      <OffthreadVideo src={staticFile('r51/walk.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${sc.toFixed(4)})`}} />
      <div style={{position: 'absolute', top: 90, left: 60, right: 60, textAlign: 'center', fontFamily: 'Inter, "Noto Color Emoji", sans-serif',
        fontWeight: 400, fontSize: 44, lineHeight: 1.42, color: '#fff'}}>  {/* текст над головой: не закрывает лицо */}
        <span style={{background: 'rgba(0,0,0,0.92)', padding: '6px 22px', borderRadius: 18, boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone'} as React.CSSProperties}>
          {text}
        </span>
      </div>
    </AbsoluteFill>
  );
};
