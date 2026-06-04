import { useCallback, useEffect, useMemo, useState } from 'react';
import * as telegram from './telegram.js';
import { createT, defaultLang } from './i18n/index.js';
import Home from './pages/Home.jsx';
import Lobby from './pages/Lobby.jsx';
import GamePage from './pages/Game.jsx';

const LANG_KEY = 'lang';
const TIME_LIMIT = 30;

export default function App() {
  const [lang, setLang] = useState(() => {
    if (typeof localStorage !== 'undefined') {
      return localStorage.getItem(LANG_KEY) || defaultLang;
    }
    return defaultLang;
  });
  const [page, setPage] = useState('home');
  const [selectedGame, setSelectedGame] = useState(null);
  const [player, setPlayer] = useState(null);

  const t = useMemo(() => createT(lang), [lang]);

  useEffect(() => {
    telegram.init();
    setPlayer(telegram.getUser());
  }, []);

  const toggleLang = useCallback(() => {
    setLang((prev) => {
      const next = prev === 'am' ? 'en' : 'am';
      localStorage.setItem(LANG_KEY, next);
      return next;
    });
  }, []);

  const handleSelectGame = (game) => {
    setSelectedGame(game);
    setPage('lobby');
  };

  const handleStartGame = () => {
    setPage('game');
  };

  const handleBack = () => {
    if (page === 'game') setPage('lobby');
    else {
      setPage('home');
      setSelectedGame(null);
    }
  };

  const noopScore = () => {};
  const noopComplete = () => {};

  return (
    <div className="app">
      <header className="app-header">
        <div>
          <h1>{t('app.title')}</h1>
          <p>{t('app.subtitle')}</p>
        </div>
        <button type="button" className="lang-toggle" onClick={toggleLang}>
          {t('nav.languageToggle')}
        </button>
      </header>

      {page === 'home' && <Home t={t} onSelectGame={handleSelectGame} />}
      {page === 'lobby' && (
        <Lobby
          t={t}
          game={selectedGame}
          onBack={handleBack}
          onStart={handleStartGame}
        />
      )}
      {page === 'game' && selectedGame && (
        <GamePage
          t={t}
          lang={lang}
          player={player}
          players={player ? [player] : []}
          gameEntry={selectedGame}
          timeLimit={TIME_LIMIT}
          onBack={handleBack}
          onScore={noopScore}
          onComplete={noopComplete}
        />
      )}
    </div>
  );
}
