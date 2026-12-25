import React from 'react';
import { ChevronRight, Sparkles } from 'lucide-react';
import { DynamicIcon } from '../utils/helpers';

export function HomeView({ colleges, loading, error, onSelectCollege }) {
  return (
    <div>
      <section className="hero-section">
        <div className="hero-badge">
          <Sparkles size={13} />
          No Login Required
        </div>
        <h1 className="hero-title">Your Exam Survival Kit</h1>
        <p className="hero-subtitle">
          Question banks, smart answers &amp; last-minute subject intel — all in one place.
        </p>
        <p className="hero-prompt">👇 Select your college to get started</p>
      </section>

      <section aria-label="Select your college">
        <h2 className="section-label">SELECT YOUR COLLEGE</h2>

        {loading && (
          <div className="loading-box">
            <div className="spinner" />
            <p style={{ marginTop: 12 }}>Loading colleges from Django API…</p>
          </div>
        )}

        {error && (
          <div className="empty-box" style={{ borderColor: '#FECACA', color: '#B91C1C' }}>
            Could not load colleges: {error}. Make sure Django backend is running on port 8000.
          </div>
        )}

        {!loading && !error && (
          <div className="college-grid">
            {colleges.map((col) => (
              <button
                key={col.id}
                type="button"
                className="select-card"
                onClick={() => onSelectCollege(col)}
              >
                <div className="card-icon-badge" style={{ background: '#F6F2EA', color: col.accent_color || '#8B6E4E', marginBottom: 14 }}>
                  <DynamicIcon name={col.icon || 'landmark'} size={21} color={col.accent_color || '#8B6E4E'} />
                </div>
                <h3 className="card-title">{col.code}</h3>
                <p className="card-sub">{col.location}</p>
                <div className="card-meta-row">
                  <span className="mini-tag amber">{col.regulation}</span>
                  <span className="mini-tag">{col.branch_count || 8} branches</span>
                </div>
                <span className="select-card-chevron">
                  <ChevronRight size={18} />
                </span>
              </button>
            ))}
          </div>
        )}
      </section>
    </div>
  );
}
