import React from 'react';
import { ChevronRight } from 'lucide-react';
import { BookBadge } from './Logo';

export function SemesterView({ branch, semesters, loading, error, onSelectSemester }) {
  // Group semesters by year matching Screenshot 4 (1ST YEAR .. 4TH YEAR, 2 semesters per year)
  const grouped = semesters.reduce((acc, sem) => {
    const existing = acc.find((g) => g.year === sem.year);
    if (existing) {
      existing.items.push(sem);
    } else {
      acc.push({ year: sem.year, label: sem.year_label, items: [sem] });
    }
    return acc;
  }, []);

  return (
    <section aria-label="Select semester">
      {loading && (
        <div className="loading-box">
          <div className="spinner" />
          <p style={{ marginTop: 12 }}>Loading JNTUH R22 semesters…</p>
        </div>
      )}

      {error && (
        <div className="empty-box" style={{ borderColor: '#FECACA', color: '#B91C1C' }}>
          {error}
        </div>
      )}

      {!loading && !error && grouped.map((group) => (
        <div key={group.year} className="semester-year-block">
          <h2 className="section-label">{group.label}</h2>
          <div className="semester-grid">
            {group.items.map((sem) => {
              const hasContent = sem.subject_count > 0;
              return (
                <button
                  key={sem.id}
                  type="button"
                  className={`select-card ${hasContent ? '' : 'muted'}`}
                  disabled={!hasContent}
                  onClick={() => hasContent && onSelectSemester(sem)}
                  style={{ padding: '20px 22px' }}
                >
                  <div style={{ marginBottom: 12 }}>
                    <BookBadge color={sem.book_color} />
                  </div>
                  <h3 className="card-title">{sem.label}</h3>
                  <p className="card-sub">
                    {hasContent
                      ? `${sem.subject_count} subject${sem.subject_count === 1 ? '' : 's'} · ${sem.active_quiz_count} active quizzes`
                      : 'No content yet'}
                  </p>
                  {hasContent && (
                    <span className="select-card-chevron">
                      <ChevronRight size={17} />
                    </span>
                  )}
                </button>
              );
            })}
          </div>
        </div>
      ))}

      {branch && !loading && !error && (
        <p style={{ fontSize: 12.5, color: 'var(--text-muted)', marginTop: 8 }}>
          Showing all 8 semesters (4 years) for <strong>{branch.code}</strong> under Telangana JNTUH R22 regulation.
        </p>
      )}
    </section>
  );
}
