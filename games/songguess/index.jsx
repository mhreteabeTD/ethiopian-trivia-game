import BaseGame from '../base/BaseGame.jsx';

export default function SongGuessGame(props) {
  const { t } = props;
  return (
    <BaseGame player={props.player} t={t}>
      <p>{t('game.comingSoon')}</p>
    </BaseGame>
  );
}
