/**
 * Base layout wrapper for all game components.
 */
export default function BaseGame({ children, player, t }) {
  return (
    <div className="base-game">
      {player && t && (
        <p className="base-game-player">
          {t('game.playingAs')}: {player.first_name}
        </p>
      )}
      {children}
    </div>
  );
}

export function formatBilingualName(nameObj) {
  if (!nameObj) return '';
  const am = nameObj.am || '';
  const en = nameObj.en || '';
  return `${en} | ${am}`;
}
