export default function Timer({ seconds, t }) {
  return (
    <div className="timer">
      <span>{t('game.timeLeft')}: {seconds}s</span>
    </div>
  );
}
