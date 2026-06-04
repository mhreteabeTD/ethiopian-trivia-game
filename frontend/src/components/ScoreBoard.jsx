export default function ScoreBoard({ players = [], scores = {}, t }) {
  return (
    <div className="scoreboard">
      <h4>{t('game.score')}</h4>
      <ul>
        {players.map((p) => (
          <li key={p.id}>
            {p.first_name || p.username || p.id}: {scores[p.id] ?? 0}
          </li>
        ))}
      </ul>
    </div>
  );
}
