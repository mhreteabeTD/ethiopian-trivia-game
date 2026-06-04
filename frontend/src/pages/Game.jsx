import { Suspense, useEffect, useState } from 'react';
import ScoreBoard from '../components/ScoreBoard.jsx';
import Timer from '../components/Timer.jsx';

export default function Game({
  t,
  lang,
  player,
  players,
  gameEntry,
  timeLimit,
  onBack,
  onScore,
  onComplete,
}) {
  const [GameComponent, setGameComponent] = useState(null);

  useEffect(() => {
    if (!gameEntry?.loadComponent) return;
    let cancelled = false;
    gameEntry.loadComponent().then((mod) => {
      if (!cancelled) setGameComponent(() => mod.default);
    });
    return () => {
      cancelled = true;
    };
  }, [gameEntry]);

  const standardProps = {
    player,
    players,
    onScore,
    onComplete,
    gameData: null,
    timeLimit,
    lang,
    t,
  };

  return (
    <section className="game-page">
      <button type="button" className="lang-toggle" onClick={onBack}>
        {t('game.back')}
      </button>
      <Timer seconds={timeLimit} t={t} />
      <ScoreBoard players={players.length ? players : (player ? [player] : [])} t={t} />
      <Suspense fallback={<p>{t('lobby.waiting')}</p>}>
        {GameComponent ? (
          <GameComponent {...standardProps} />
        ) : (
          <p>{t('lobby.waiting')}</p>
        )}
      </Suspense>
    </section>
  );
}
