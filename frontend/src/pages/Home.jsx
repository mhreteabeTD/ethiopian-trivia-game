import { games } from '@games/registry.js';

export default function Home({ t, onSelectGame }) {
  return (
    <section>
      <h2>{t('home.chooseGame')}</h2>
      <div className="game-grid">
        {games.map((game) => (
          <button
            key={game.id}
            type="button"
            className="game-card"
            onClick={() => onSelectGame(game)}
          >
            <span className="game-card-icon" aria-hidden>
              {game.icon}
            </span>
            <div>
              <h3>{t(`games.${game.id}.title`)}</h3>
              <p>{t(`games.${game.id}.description`)}</p>
            </div>
          </button>
        ))}
      </div>
    </section>
  );
}
