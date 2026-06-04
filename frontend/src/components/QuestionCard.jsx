export default function QuestionCard({ children, label }) {
  return (
    <div className="question-card">
      {label && <strong>{label}</strong>}
      {children}
    </div>
  );
}
