export default function Lobby({ t, game, onBack, onStart }) {
  return (
    <section className="lobby">
      <h2>{t(`games.${game?.id}.title`)}</h2>
      <p>{t('lobby.waiting')}</p>
      <button type="button" className="lang-toggle" onClick={onStart}>
        {t('lobby.startGame')}
      </button>
      <button type="button" className="lang-toggle" onClick={onBack} style={{ marginTop: '0.5rem' }}>
        {t('lobby.back')}
      </button>
    </section>
  );
}
