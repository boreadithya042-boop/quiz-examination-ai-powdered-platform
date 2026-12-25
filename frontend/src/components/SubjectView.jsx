import React, { useMemo, useState } from 'react';
import { ChevronRight, Search } from 'lucide-react';
import { DynamicIcon } from '../utils/helpers';

export function SubjectView({ semester, subjects, loading, error, onSelectSubject }) {
  const [search, setSearch] = useState('');
  const [category, setCategory] = useState('All');

  const categories = useMemo(() => {
    const uniq = Array.from(new Set(subjects.map((s) => s.category)));
    return ['All', ...uniq];
  }, [subjects]);

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    return subjects.filter((s) => {
      const catOk = category === 'All' || s.category === category;
      const qOk = !q || s.title.toLowerCase().includes(q) || s.code.toLowerCase().includes(q) || (s.jntuh_code || '').toLowerCase().includes(q);
      return catOk && qOk;
    });
  }, [subjects, search, category]);

  return (
    <section aria-label="Select subject">
      <div className="section-header-row">
        <div>
          <h2 className="section-label">SELECT SUBJECT</h2>
          {semester && (
            <p style={{ margin: '5px 0 0', fontSize: 13, color: 'var(--text-muted)' }}>
              {semester.year_label} &middot; {semester.label} &middot; Click any subject for active quizzes, exams &amp; AI summaries
            </p>
          )}
        </div>

        <div className="filter-bar">
          <div className="search-input-wrap">
            <Search size={15} />
            <input
              type="text"
              className="text-input"
              placeholder="Search subject or code…"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />
          </div>
        </div>
      </div>

      {categories.length > 2 && (
        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', marginBottom: 18 }}>
          {categories.map((cat) => (
            <button
              key={cat}
              type="button"
              className={`chip-btn ${category === cat ? 'active' : ''}`}
              onClick={() => setCategory(cat)}
            >
              {cat}
            </button>
          ))}
        </div>
      )}

      {loading && (
        <div className="loading-box">
          <div className="spinner" />
          <p style={{ marginTop: 12 }}>Loading JNTUH R22 subjects…</p>
        </div>
      )}

      {error && (
        <div className="empty-box" style={{ borderColor: '#FECACA', color: '#B91C1C' }}>
          {error}
        </div>
      )}

      {!loading && !error && filtered.length === 0 && (
        <div className="empty-box">No subjects matched your filter.</div>
      )}

      {!loading && !error && filtered.length > 0 && (
        <div className="subject-grid">
          {filtered.map((subj) => (
            <button
              key={subj.id}
              type="button"
              className="select-card"
              onClick={() => onSelectSubject(subj)}
            >
              <div
                className="card-icon-badge sm"
                style={{
                  background: subj.icon_bg || '#EFF6FF',
                  color: subj.icon_color || '#2563EB',
                  marginBottom: 14,
                }}
              >
                <DynamicIcon name={subj.icon || 'book'} size={18} color={subj.icon_color || '#2563EB'} />
              </div>

              <h3 className="card-title" style={{ fontSize: 15.5 }}>{subj.title}</h3>
              <p className="card-sub">
                {subj.code} &middot; {subj.question_count} questions
              </p>

              <div className="card-meta-row">
                <span className="mini-tag green">{subj.active_quiz_count} quiz{subj.active_quiz_count === 1 ? '' : 'zes'}</span>
                <span className="mini-tag amber">{subj.active_exam_count} exam{subj.active_exam_count === 1 ? '' : 's'}</span>
              </div>

              <span className="select-card-chevron">
                <ChevronRight size={17} />
              </span>
            </button>
          ))}
        </div>
      )}
    </section>
  );
}
