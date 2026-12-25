import React, { useState } from 'react';
import {
  Award, BarChart3, BookOpen, CheckCircle2, ChevronDown, ChevronUp,
  Clock, FileText, Play, Sparkles, UserCheck, Zap,
} from 'lucide-react';
import { api } from '../api/client';
import { DynamicIcon, formatShortDate, SimpleMarkdown } from '../utils/helpers';

export function SubjectDetailView({
  detail,
  loading,
  error,
  studentProfile,
  onUpdateProfile,
  onStartQuiz,
  onOpenAttempt,
  onAskAI,
}) {
  const [activeTab, setActiveTab] = useState('quizzes');
  const [expandedUnit, setExpandedUnit] = useState(1);
  const [openAnswers, setOpenAnswers] = useState({});
  const [aiSummaries, setAiSummaries] = useState({});
  const [summarizingId, setSummarizingId] = useState(null);

  if (loading) {
    return (
      <div className="loading-box">
        <div className="spinner" />
        <p style={{ marginTop: 12 }}>Loading subject quizzes, syllabus &amp; analytics…</p>
      </div>
    );
  }

  if (error || !detail) {
    return (
      <div className="empty-box" style={{ borderColor: '#FECACA', color: '#B91C1C' }}>
        {error || 'Subject details unavailable.'}
      </div>
    );
  }

  const { subject, syllabus_units, quizzes_exams, question_bank, stats } = detail;
  const activeQuizzes = quizzes_exams.filter((q) => q.exam_type === 'quiz' || q.exam_type === 'unit_test');
  const activeExams = quizzes_exams.filter((q) => q.exam_type === 'exam');

  const handleToggleAnswer = (id) => {
    setOpenAnswers((prev) => ({ ...prev, [id]: !prev[id] }));
  };

  const handleGenerateQBSummary = async (item) => {
    setSummarizingId(item.id);
    try {
      const res = await api.getQuestionBankAISummary(item.id);
      setAiSummaries((prev) => ({ ...prev, [item.id]: res }));
    } catch (err) {
      setAiSummaries((prev) => ({
        ...prev,
        [item.id]: { summary: `Could not generate summary: ${err.message}`, provider: 'error' },
      }));
    } finally {
      setSummarizingId(null);
    }
  };

  return (
    <div>
      {/* Subject Hero Banner */}
      <div className="subject-banner">
        <div className="subject-banner-left">
          <div
            className="card-icon-badge"
            style={{
              width: 52,
              height: 52,
              borderRadius: 14,
              background: subject.icon_bg || '#EFF6FF',
              color: subject.icon_color || '#2563EB',
            }}
          >
            <DynamicIcon name={subject.icon || 'book'} size={26} color={subject.icon_color || '#2563EB'} />
          </div>
          <div>
            <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', marginBottom: 4 }}>
              <span className="mini-tag amber">{subject.regulation}</span>
              <span className="mini-tag">{subject.code}</span>
              {subject.jntuh_code && subject.jntuh_code !== subject.code && (
                <span className="mini-tag blue">JNTUH Eq: {subject.jntuh_code}</span>
              )}
              <span className="mini-tag">{subject.credits} Credits</span>
              <span className="mini-tag">{subject.category}</span>
            </div>
            <h1>{subject.title}</h1>
            <p>{subject.overview}</p>
          </div>
        </div>

        <div className="subject-banner-actions">
          {quizzes_exams[0] && (
            <button type="button" className="btn-primary" onClick={() => onStartQuiz(quizzes_exams[0])}>
              <Play size={15} />
              Start Active Quiz
            </button>
          )}
          <button
            type="button"
            className="btn-secondary"
            onClick={() => onAskAI(`Summarize the most important JNTUH R22 concepts and 10-mark questions for ${subject.title}`)}
          >
            <Sparkles size={15} />
            Ask AI Tutor
          </button>
        </div>
      </div>

      {/* Optional No-Login Student Identity Strip */}
      <div className="profile-strip">
        <span className="profile-strip-label">
          <UserCheck size={15} color="var(--amber)" />
          Track My Score (Optional):
        </span>
        <input
          type="text"
          className="text-input"
          placeholder="Student Name (e.g. Aarav)"
          value={studentProfile.name}
          onChange={(e) => onUpdateProfile({ ...studentProfile, name: e.target.value })}
        />
        <input
          type="text"
          className="text-input"
          placeholder="Roll No (e.g. 22WJ1A0501)"
          value={studentProfile.rollNumber}
          onChange={(e) => onUpdateProfile({ ...studentProfile, rollNumber: e.target.value.toUpperCase() })}
        />
        <span style={{ fontSize: 12, color: 'var(--text-muted)' }}>
          No login required — attempts auto-save to your performance dashboard.
        </span>
      </div>

      {/* Tabs */}
      <div className="tabs-bar" role="tablist">
        <button
          type="button"
          className={`tab-btn ${activeTab === 'quizzes' ? 'active' : ''}`}
          onClick={() => setActiveTab('quizzes')}
        >
          <Zap size={15} />
          Active Quizzes &amp; Exams ({quizzes_exams.length})
        </button>
        <button
          type="button"
          className={`tab-btn ${activeTab === 'syllabus' ? 'active' : ''}`}
          onClick={() => setActiveTab('syllabus')}
        >
          <BookOpen size={15} />
          JNTUH R22 Syllabus ({syllabus_units.length} Units)
        </button>
        <button
          type="button"
          className={`tab-btn ${activeTab === 'bank' ? 'active' : ''}`}
          onClick={() => setActiveTab('bank')}
        >
          <FileText size={15} />
          Question Bank &amp; Smart Answers ({question_bank.length})
        </button>
        <button
          type="button"
          className={`tab-btn ${activeTab === 'stats' ? 'active' : ''}`}
          onClick={() => setActiveTab('stats')}
        >
          <BarChart3 size={15} />
          Subject Analytics
        </button>
      </div>

      {/* TAB 1: Active Quizzes & Subject-Wise Examinations */}
      {activeTab === 'quizzes' && (
        <div>
          <h3 className="section-label">ACTIVE QUIZZES &amp; UNIT TESTS</h3>
          <div className="quiz-grid" style={{ marginBottom: 28 }}>
            {activeQuizzes.map((q) => (
              <div key={q.id} className="quiz-card">
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8 }}>
                    <span className="mini-tag green">● Active Quiz</span>
                    <span className={`mini-tag ${q.difficulty === 'Hard' ? 'red' : q.difficulty === 'Easy' ? 'blue' : 'amber'}`}>
                      {q.difficulty}
                    </span>
                  </div>
                  <h3>{q.title}</h3>
                  <p>{q.description}</p>
                </div>

                <div>
                  <div className="quiz-meta-grid" style={{ marginBottom: 14 }}>
                    <span><Clock size={14} /> {q.duration_minutes} mins</span>
                    <span><FileText size={14} /> {q.question_count} Qs</span>
                    <span><Award size={14} /> {q.total_marks} marks</span>
                    {q.best_percentage != null && (
                      <span style={{ color: '#15803D' }}>
                        <CheckCircle2 size={14} /> Best: {Math.round(q.best_percentage)}%
                      </span>
                    )}
                  </div>
                  <button
                    type="button"
                    className="btn-primary"
                    style={{ width: '100%' }}
                    onClick={() => onStartQuiz(q)}
                  >
                    <Play size={15} />
                    Start Quiz + AI Summary
                  </button>
                </div>
              </div>
            ))}
          </div>

          <h3 className="section-label">SUBJECT-WISE EXAMINATIONS (MCQ + DESCRIPTIVE AI GRADING)</h3>
          <div className="quiz-grid">
            {activeExams.map((q) => (
              <div key={q.id} className="quiz-card" style={{ borderColor: 'var(--amber-pill-border)', background: 'linear-gradient(180deg, #FFFFFF 0%, #FFFDF7 100%)' }}>
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8 }}>
                    <span className="mini-tag amber">📝 Subject-Wise Exam</span>
                    <span className="mini-tag purple">AI Answer Review</span>
                  </div>
                  <h3>{q.title}</h3>
                  <p>{q.description}</p>
                </div>

                <div>
                  <div className="quiz-meta-grid" style={{ marginBottom: 14 }}>
                    <span><Clock size={14} /> {q.duration_minutes} mins</span>
                    <span><FileText size={14} /> {q.question_count} Qs</span>
                    <span><Award size={14} /> {q.total_marks} marks</span>
                    <span>Pass: {q.pass_percentage}%</span>
                  </div>
                  <button
                    type="button"
                    className="btn-primary"
                    style={{ width: '100%' }}
                    onClick={() => onStartQuiz(q)}
                  >
                    <Play size={15} />
                    Begin Examination
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* TAB 2: JNTUH R22 5-Unit Syllabus */}
      {activeTab === 'syllabus' && (
        <div className="syllabus-list">
          {syllabus_units.map((u) => {
            const isOpen = expandedUnit === u.unit_number;
            return (
              <div key={u.id} className="syllabus-card">
                <button
                  type="button"
                  className="syllabus-head"
                  onClick={() => setExpandedUnit(isOpen ? null : u.unit_number)}
                >
                  <div className="syllabus-head-left">
                    <span className="unit-pill">UNIT {u.unit_number}</span>
                    <div>
                      <div style={{ fontSize: 15.5, fontWeight: 700, color: 'var(--text-primary)' }}>{u.title}</div>
                      <div style={{ fontSize: 12.5, color: 'var(--text-muted)', marginTop: 2 }}>
                        {(u.topics || []).length} key syllabus topics
                      </div>
                    </div>
                  </div>
                  {isOpen ? <ChevronUp size={18} color="var(--text-muted)" /> : <ChevronDown size={18} color="var(--text-muted)" />}
                </button>

                {isOpen && (
                  <div className="syllabus-body">
                    <p style={{ margin: '14px 0 0', fontSize: 13.5, color: 'var(--text-secondary)', lineHeight: 1.55 }}>
                      {u.summary}
                    </p>
                    <div className="topic-pills">
                      {(u.topics || []).map((t, idx) => (
                        <span key={idx} className="topic-pill">{t}</span>
                      ))}
                    </div>
                    <div style={{ marginTop: 14 }}>
                      <button
                        type="button"
                        className="btn-secondary"
                        style={{ padding: '7px 14px', fontSize: 12.5 }}
                        onClick={() => onAskAI(`Summarize Unit ${u.unit_number} (${u.title}) of ${subject.title} (${subject.code}) with key exam points`)}
                      >
                        <Sparkles size={14} />
                        Explain Unit {u.unit_number} with Gemini AI
                      </button>
                    </div>
                  </div>
                )}
              </div>
            );
          })}
        </div>
      )}

      {/* TAB 3: Question Bank & Smart Answers */}
      {activeTab === 'bank' && (
        <div className="qb-list">
          {question_bank.map((item) => {
            const isAnsOpen = !!openAnswers[item.id];
            const aiSum = aiSummaries[item.id];
            return (
              <div key={item.id} className="qb-card">
                <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', alignItems: 'center' }}>
                  <span className="unit-pill">UNIT {item.unit_number}</span>
                  <span className="mini-tag amber">{item.marks} Marks</span>
                  <span className={`mini-tag ${item.difficulty === 'Hard' ? 'red' : item.difficulty === 'Easy' ? 'blue' : 'green'}`}>
                    {item.difficulty}
                  </span>
                </div>
                <p className="qb-question">{item.question_text}</p>

                <div style={{ display: 'flex', gap: 10, marginTop: 14, flexWrap: 'wrap' }}>
                  <button
                    type="button"
                    className="btn-secondary"
                    style={{ padding: '7px 14px', fontSize: 12.5 }}
                    onClick={() => handleToggleAnswer(item.id)}
                  >
                    {isAnsOpen ? 'Hide Model Answer' : 'View Model Answer'}
                  </button>
                  <button
                    type="button"
                    className="btn-secondary"
                    style={{ padding: '7px 14px', fontSize: 12.5, borderColor: 'var(--amber-pill-border)', color: 'var(--amber-dark)', background: 'var(--amber-soft)' }}
                    disabled={summarizingId === item.id}
                    onClick={() => handleGenerateQBSummary(item)}
                  >
                    <Sparkles size={14} />
                    {summarizingId === item.id ? 'Summarizing…' : 'AI Cheat-Card Summary'}
                  </button>
                </div>

                {isAnsOpen && (
                  <div className="qb-answer">
                    <strong>Model Answer:</strong>
                    <div style={{ marginTop: 6 }}>{item.answer_text}</div>
                  </div>
                )}

                {aiSum && (
                  <div className="ai-summary-box">
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
                      <strong style={{ color: 'var(--amber-dark)', fontSize: 12.5, display: 'inline-flex', alignItems: 'center', gap: 5 }}>
                        <Sparkles size={14} /> AI Exam-Ready Summary
                      </strong>
                      <span className="mini-tag amber">
                        {aiSum.provider === 'gemini' ? 'Gemini Live' : 'Smart Summary'}
                      </span>
                    </div>
                    <SimpleMarkdown text={aiSum.summary} />
                  </div>
                )}
              </div>
            );
          })}
        </div>
      )}

      {/* TAB 4: Subject Analytics */}
      {activeTab === 'stats' && (
        <div>
          <div className="kpi-grid">
            <div className="kpi-card">
              <div className="kpi-label">Attempts</div>
              <div className="kpi-value">{stats.total_attempts}</div>
              <div className="kpi-foot">Recorded for {subject.code}</div>
            </div>
            <div className="kpi-card">
              <div className="kpi-label">Average Score</div>
              <div className="kpi-value">{stats.average_score}%</div>
              <div className="kpi-foot">Across quizzes &amp; exams</div>
            </div>
            <div className="kpi-card">
              <div className="kpi-label">Best Score</div>
              <div className="kpi-value" style={{ color: 'var(--green)' }}>{stats.best_score}%</div>
              <div className="kpi-foot">Personal/cohort peak</div>
            </div>
            <div className="kpi-card">
              <div className="kpi-label">Pass Rate</div>
              <div className="kpi-value">{stats.pass_rate}%</div>
              <div className="kpi-foot">JNTUH R22 threshold (40%)</div>
            </div>
          </div>

          <div className="charts-grid">
            <div className="panel">
              <div className="panel-header">
                <div>
                  <h3 className="panel-title">Unit-Wise Mastery</h3>
                  <p className="panel-sub">Accuracy across Units 1–5</p>
                </div>
              </div>
              {stats.unit_mastery.map((u) => (
                <div key={u.unit_number} className="bar-row">
                  <span className="bar-row-label">{u.unit}</span>
                  <div className="progress-track" style={{ flex: 1 }}>
                    <div
                      className="progress-fill"
                      style={{
                        width: `${u.accuracy}%`,
                        background: u.accuracy >= 70 ? '#16A34A' : u.accuracy >= 45 ? '#D97706' : '#DC2626',
                      }}
                    />
                  </div>
                  <span className="bar-row-val">{u.total > 0 ? `${Math.round(u.accuracy)}%` : '—'}</span>
                </div>
              ))}
            </div>

            <div className="panel">
              <div className="panel-header">
                <div>
                  <h3 className="panel-title">Recent Attempts</h3>
                  <p className="panel-sub">Click any row to open its AI summary report</p>
                </div>
              </div>
              {stats.recent_attempts.length === 0 ? (
                <p style={{ color: 'var(--text-muted)', fontSize: 13 }}>No attempts recorded yet — be the first!</p>
              ) : (
                <div className="table-wrap">
                  <table className="data-table">
                    <thead>
                      <tr>
                        <th>Student</th>
                        <th>Score</th>
                        <th>Grade</th>
                        <th>Date</th>
                      </tr>
                    </thead>
                    <tbody>
                      {stats.recent_attempts.map((a) => (
                        <tr key={a.id} onClick={() => onOpenAttempt(a.id)}>
                          <td>
                            <strong style={{ color: 'var(--text-primary)' }}>{a.student_name}</strong>
                            {a.roll_number && <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>{a.roll_number}</div>}
                          </td>
                          <td>{Math.round(a.percentage)}%</td>
                          <td><span className={`mini-tag ${a.passed ? 'green' : 'red'}`}>{a.grade}</span></td>
                          <td>{formatShortDate(a.submitted_at)}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
