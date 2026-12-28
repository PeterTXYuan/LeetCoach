type ProblemHeaderProps = {
  title: string;
  titleId?: string;
  loaded: boolean;
};

export function ProblemHeader({ title, loaded, titleId = "problem-title" }: ProblemHeaderProps) {
  return (
    <section className="problem-card detected" aria-labelledby={titleId}>
      <div className="problem-heading-row">
        {loaded && <div
          className="status-dot"
          aria-label="Coach guide available"
          role="img"
        />}
        <h2 id={titleId} className="problem-title">
          {title}
        </h2>
      </div>
    </section>
  );
}
