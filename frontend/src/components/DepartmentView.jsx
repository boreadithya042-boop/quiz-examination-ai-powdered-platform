import React from 'react';
import { ChevronRight } from 'lucide-react';
import { DynamicIcon } from '../utils/helpers';

export function DepartmentView({ college, branches, loading, error, onSelectBranch }) {
  return (
    <section aria-label="Select department">
      <div className="section-header-row">
        <div>
          <h2 className="section-label">SELECT DEPARTMENT</h2>
          {college && (
            <p style={{ margin: '6px 0 0', fontSize: 13, color: 'var(--text-muted)' }}>
              {college.name} &middot; {college.affiliation} &middot; {college.regulation} Regulation
            </p>
          )}
        </div>
      </div>

      {loading && (
        <div className="loading-box">
          <div className="spinner" />
          <p style={{ marginTop: 12 }}>Loading engineering branches…</p>
        </div>
      )}

      {error && (
        <div className="empty-box" style={{ borderColor: '#FECACA', color: '#B91C1C' }}>
          {error}
        </div>
      )}

      {!loading && !error && (
        <div className="branch-grid">
          {branches.map((br) => (
            <button
              key={br.id}
              type="button"
              className="select-card"
              onClick={() => onSelectBranch(br)}
            >
              <div
                className="card-icon-badge"
                style={{ background: br.accent_bg || '#EFF6FF', color: br.accent_color || '#2563EB', marginBottom: 14 }}
              >
                <DynamicIcon name={br.icon || 'laptop'} size={21} color={br.accent_color || '#2563EB'} />
              </div>
              <h3 className="card-title">{br.code}</h3>
              <p className="card-sub">{br.name}</p>
              <div className="card-meta-row">
                <span className="mini-tag">{br.subject_count} subjects</span>
                <span className="mini-tag green">{br.quiz_count} active quizzes</span>
              </div>
              <span className="select-card-chevron">
                <ChevronRight size={18} />
              </span>
            </button>
          ))}
        </div>
      )}
    </section>
  );
}
