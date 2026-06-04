import BaseGame from '../base/BaseGame.jsx';

export default function TemplateGame(props) {
  const { t } = props;
  return (
    <BaseGame player={props.player} t={t}>
      <p>{t('game.comingSoon')}</p>
    </BaseGame>
  );
}
