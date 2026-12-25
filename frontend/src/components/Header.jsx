import React from 'react';
import { BarChart3, ChevronRight, Sparkles } from 'lucide-react';
import { LogoMark } from './Logo';

export function Header({
  college,
  branch,
  semester,
  subject,
  view,
  onGoHome,
  onGoBranches,
  onGoSemesters,
  onGoSubjects,
  onGoSubjectDetail,
  onOpenDashboard,
  onOpenAI,
}) {
  return (
    <header className="site-header">
      <div className="header-inner">
        <div className="header-left">
          <button type="button" className="logo-btn" onClick={onGoHome} title="Back to College Selection">
            <LogoMark size={34} />
            <div className="logo-text">
              <span className="brand-title">It&apos;s Exam Babe</span>
              <span className="brand-sub">{college ? `${college.code} STUDENT HUB` : 'GNITC STUDENT HUB'}</span>
            </div>
          </button>

          {view !== 'home' && view !== 'dashboard' && college && (
            <nav className="breadcrumb-nav" aria-label="Breadcrumb">
              <button
                type="button"
                className={`crumb-btn ${view === 'branches' ? 'active' : ''}`}
                onClick={onGoBranches}
              >
                {college.code}
              </button>

              {branch && (
                <>
                  <span className="crumb-sep"><ChevronRight size={14} /></span>
                  <button
                    type="button"
                    className={`crumb-btn ${view === 'semesters' ? 'active' : ''}`}
                    onClick={onGoSemesters}
                  >
                    {branch.code}
                  </button>
                </>
              )}

              {semester && (
                <>
                  <span className="crumb-sep"><ChevronRight size={14} /></span>
                  <button
                    type="button"
                    className={`crumb-btn ${view === 'subjects' ? 'active' : ''}`}
                    onClick={onGoSubjects}
                  >
                    {semester.label}
                  </button>
                </>
              )}

              {subject && (view === 'subject-detail' || view === 'runner' || view === 'result') && (
                <>
                  <span className="crumb-sep"><ChevronRight size={14} /></span>
                  <button
                    type="button"
                    className="crumb-btn active"
                    onClick={onGoSubjectDetail}
                  >
                    {subject.title.length > 22 ? `${subject.title.slice(0, 20)}…` : subject.title}
                  </button>
                </>
              )}
            </nav>
          )}

          {view === 'dashboard' && (
            <nav className="breadcrumb-nav" aria-label="Breadcrumb">
              <span className="crumb-btn active">Performance Dashboard</span>
            </nav>
          )}
        </div>

        <div className="header-actions">
          <button
            type="button"
            className={`nav-pill ${view === 'dashboard' ? 'active' : ''}`}
            onClick={onOpenDashboard}
          >
            <BarChart3 size={15} />
            <span className="hide-sm">Dashboard</span>
          </button>
          <button type="button" className="nav-pill ai-pill" onClick={onOpenAI}>
            <Sparkles size={15} />
            <span className="hide-sm">Ask AI</span>
          </button>
        </div>
      </div>
    </header>
  );
}
