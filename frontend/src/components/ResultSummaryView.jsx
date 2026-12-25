import React, { useMemo, useState } from 'react';
import {
  ArrowLeft, BarChart3, CheckCircle2, Clock, RefreshCw, Sparkles, XCircle,
} from 'lucide-react';
import { formatDuration } from '../utils/helpers';

export function ResultSummaryView({
  attempt,
  onBackToSubject,
  onOpenDashboard,
  onRegenerateAI,
  regenerating,
  onAskAI,
}) {
  const [filter, setFilter] = useState('all');

  const answers = attempt?.answers || [];
  const filteredAnswers = useMemo(() => {
    if (filter === 'correct') return answers.filter((a) => a.is_correct);
    if (filter === 'wrong') return answers.filter((a) => !a.is_correct);
    return answers;
  }, [answers, filter]);

  if (!attempt) return null;

  const ai = attempt.ai_summary || {};
  const unitRows = Object.entries(attempt.unit_breakdown || {}).sort((a, b) => Number(a[0]) - Number(b[0]));
  const letters = ['A', 'B', 'C', 'D', 'E'];

  return (
    <div>
      {/* Score Hero */}
      <div className="result-hero">
        <div style={{ display: 'flex', alignItems: 'center', gap: 22, flexWrap: 'wrap' }}>
          <div className={`score-ring ${attempt.passed ? 'pass' : 'fail'}`}>
            <strong>{Math.round(attempt.percentage)}%</strong>
            <span>Grade {attempt.grade}</span>
          </div>

          <div>
            <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', marginBottom: 6 }}>
              <span className={`mini-tag ${attempt.passed ? 'green' : 'red'}`}>
                {attempt.passed ? 'PASSED' : 'NEEDS REVISION'}
              </span>
              <span className="mini-tag amber">{attempt.subject_code}</span>
              <span className="mini-tag">{attempt.college_code} · {attempt.branch_code}</span>
              {attempt.is_sample && <span className="mini-tag blue">Sample Cohort Record</span>}
            </div>
            <h1 style={{ margin: '4px 0 6px', fontSize: 24, fontWeight: 800 }}>{attempt.quiz_title}</h1>
            <p style={{ margin: 0, fontSize: 13.5, color: 'var(--text-secondary)' }}>
              <strong>{attempt.student_name}</strong>
              {attempt.roll_number ? ` (${attempt.roll_number})` : ''} &middot; Score:{' '}
              <strong>{attempt.score_obtained}/{attempt.total_marks}</strong> &middot;{' '}
              <Clock size={13} style={{ verticalAlign: 'middle' }} /> {formatDuration(attempt.time_taken_seconds)}
            </p>
            <div style={{ display: 'flex', gap: 14, marginTop: 10, fontSize: 12.5, fontWeight: 600 }}>
              <span style={{ color: 'var(--green)' }}>✓ {attempt.correct_count} Correct</span>
              <span style={{ color: 'var(--red)' }}>✕ {attempt.wrong_count} Wrong</span>
              <span style={{ color: 'var(--text-muted)' }}>○ {attempt.unanswered_count} Unanswered</span>
            </div>
          </div>
        </div>

        <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap' }}>
          <button type="button" className="btn-secondary" onClick={onBackToSubject}>
            <ArrowLeft size={15} />
            Back to Subject
          </button>
          <button type="button" className="btn-primary" onClick={onOpenDashboard}>
            <BarChart3 size={15} />
            Performance Dashboard
          </button>
        </div>
      </div>

      {/* AI Performance Summary Card */}
      <div className="ai-hero-card">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 12, flexWrap: 'wrap' }}>
          <div>
            <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 6 }}>
              <Sparkles size={18} color="var(--amber)" />
              <h2 style={{ margin: 0, fontSize: 18, fontWeight: 800 }}>AI Answer &amp; Performance Summary</h2>
              <span className={`mini-tag ${ai.generated_by === 'gemini' ? 'green' : 'amber'}`}>
                {ai.generated_by === 'gemini' ? 'Gemini AI Live' : 'Smart AI Summarizer'}
              </span>
            </div>
            <p style={{ margin: '6px 0 0', fontSize: 14.5, lineHeight: 1.6, color: 'var(--text-primary)' }}>
              {ai.executive_summary || 'AI summary ready below.'}
            </p>
          </div>

          <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
            <button
              type="button"
              className="btn-secondary"
              style={{ padding: '7px 12px', fontSize: 12.5 }}
              disabled={regenerating}
              onClick={onRegenerateAI}
            >
              <RefreshCw size={13} />
              {regenerating ? 'Refreshing…' : 'Regenerate AI'}
            </button>
            <button
              type="button"
              className="btn-primary"
              style={{ padding: '7px 12px', fontSize: 12.5 }}
              onClick={() => onAskAI(`I just scored ${Math.round(attempt.percentage)}% in ${attempt.subject_title} (${attempt.subject_code}). Help me revise my weak units: ${(ai.weak_units || []).join(', ')}`)}
            >
              <Sparkles size={13} />
              Discuss in AI Chat
            </button>
          </div>
        </div>

        <div className="ai-grid">
          <div className="ai-subcard">
            <h4>💪 Strong Units</h4>
            <ul>
              {(ai.strong_units || []).map((s, i) => <li key={i}>{s}</li>)}
            </ul>
          </div>
          <div className="ai-subcard">
            <h4>🎯 Focus / Weak Units</h4>
            <ul>
              {(ai.weak_units || []).map((s, i) => <li key={i}>{s}</li>)}
            </ul>
          </div>
          <div className="ai-subcard">
            <h4>🗺️ Personalized Revision Plan</h4>
            <ul>
              {(ai.study_plan || []).map((s, i) => <li key={i}>{s}</li>)}
            </ul>
          </div>
          <div className="ai-subcard">
            <h4>⚡ Key Exam Takeaways</h4>
            <ul>
              {(ai.key_concepts || []).map((s, i) => <li key={i}>{s}</li>)}
            </ul>
          </div>
        </div>

        {ai.motivational_note && (
          <p style={{ margin: '14px 0 0', fontSize: 13, fontStyle: 'italic', color: 'var(--amber-dark)', fontWeight: 600 }}>
            &ldquo;{ai.motivational_note}&rdquo;
          </p>
        )}
      </div>

      {/* Unit Mastery Bars */}
      {unitRows.length > 0 && (
        <div className="panel" style={{ marginBottom: 22 }}>
          <h3 className="panel-title" style={{ marginBottom: 14 }}>Unit-Wise Accuracy Breakdown</h3>
          {unitRows.map(([uKey, st]) => (
            <div key={uKey} className="bar-row">
              <span className="bar-row-label">Unit {uKey}</span>
              <div className="progress-track" style={{ flex: 1 }}>
                <div
                  className="progress-fill"
                  style={{
                    width: `${st.accuracy}%`,
                    background: st.accuracy >= 70 ? '#16A34A' : st.accuracy >= 45 ? '#D97706' : '#DC2626',
                  }}
                />
              </div>
              <span className="bar-row-val">{Math.round(st.accuracy)}%</span>
            </div>
          ))}
        </div>
      )}

      {/* Question-by-Question AI Summarized Answers */}
      <div className="section-header-row">
        <h3 className="section-label">QUESTION-BY-QUESTION AI SUMMARIZED ANSWERS</h3>
        <div style={{ display: 'flex', gap: 8 }}>
          {['all', 'correct', 'wrong'].map((f) => (
            <button
              key={f}
              type="button"
              className={`chip-btn ${filter === f ? 'active' : ''}`}
              onClick={() => setFilter(f)}
            >
              {f === 'all' ? `All (${answers.length})` : f === 'correct' ? `Correct (${attempt.correct_count})` : `Review (${answers.length - attempt.correct_count})`}
            </button>
          ))}
        </div>
      </div>

      <div className="qb-list">
        {filteredAnswers.map((ans) => {
          const sum = ans.ai_question_summary || {};
          return (
            <div
              key={ans.id}
              className="qb-card"
              style={{ borderLeft: `4px solid ${ans.is_correct ? 'var(--green)' : 'var(--red)'}` }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
                <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
                  <span className="unit-pill">Q{ans.question_order} · UNIT {ans.unit_number}</span>
                  <span className={`mini-tag ${ans.is_correct ? 'green' : 'red'}`}>
                    {ans.is_correct ? <><CheckCircle2 size={11} /> Correct</> : <><XCircle size={11} /> Needs Review</>}
                  </span>
                </div>
                <span className="mini-tag amber">{ans.marks_awarded}/{ans.max_marks} marks</span>
              </div>

              <p className="qb-question">{ans.question_text}</p>

              {ans.question_type === 'mcq' ? (
                <div style={{ marginTop: 12, display: 'flex', flexDirection: 'column', gap: 6, fontSize: 13.5 }}>
                  <div>
                    <strong style={{ color: 'var(--text-muted)' }}>Your Answer: </strong>
                    <span style={{ color: ans.is_correct ? 'var(--green)' : 'var(--red)', fontWeight: 600 }}>
                      {ans.selected_option_index != null && ans.options?.[ans.selected_option_index]
                        ? `${letters[ans.selected_option_index]}. ${ans.options[ans.selected_option_index]}`
                        : 'Not answered'}
                    </span>
                  </div>
                  {!ans.is_correct && ans.correct_option_index != null && (
                    <div>
                      <strong style={{ color: 'var(--text-muted)' }}>Correct Answer: </strong>
                      <span style={{ color: 'var(--green)', fontWeight: 700 }}>
                        {letters[ans.correct_option_index]}. {ans.options?.[ans.correct_option_index]}
                      </span>
                    </div>
                  )}
                </div>
              ) : (
                <div className="qb-answer">
                  <div><strong>Your Written Answer:</strong> {ans.written_answer || <em>No answer entered.</em>}</div>
                  <div style={{ marginTop: 8 }}><strong>Model Answer:</strong> {ans.model_answer}</div>
                </div>
              )}

              <div className="ai-summary-box">
                <div style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12.5, fontWeight: 800, color: 'var(--amber-dark)', marginBottom: 6 }}>
                  <Sparkles size={14} /> AI Summarized Explanation
                </div>
                {sum.feedback && <p style={{ margin: '0 0 6px', fontWeight: 600 }}>{sum.feedback}</p>}
                {sum.summary && <p style={{ margin: '0 0 6px', color: 'var(--text-secondary)' }}>{sum.summary}</p>}
                {sum.key_takeaway && (
                  <div style={{ fontSize: 12.5, color: 'var(--amber-dark)', fontWeight: 700 }}>
                    ⚡ {sum.key_takeaway}
                  </div>
                )}
                {sum.exam_tip && (
                  <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 4 }}>
                    💡 {sum.exam_tip}
                  </div>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
