import React, { useEffect, useRef, useState } from 'react';
import {
  ArrowLeft, ArrowRight, CheckCircle2, Clock, Flag, Send,
} from 'lucide-react';
import { formatDuration } from '../utils/helpers';

export function QuizExamRunner({
  quiz,
  studentProfile,
  onCancel,
  onSubmit,
  submitting,
}) {
  const questions = quiz?.questions || [];
  const totalSeconds = (quiz?.duration_minutes || 10) * 60;

  const [currentIdx, setCurrentIdx] = useState(0);
  const [answers, setAnswers] = useState({});
  const [marked, setMarked] = useState({});
  const [secondsLeft, setSecondsLeft] = useState(totalSeconds);
  const [confirmOpen, setConfirmOpen] = useState(false);

  const submittedRef = useRef(false);
  const elapsedRef = useRef(0);

  const doSubmit = () => {
    if (submittedRef.current) return;
    submittedRef.current = true;
    setConfirmOpen(false);
    const formatted = questions.map((q) => ({
      question_id: q.id,
      selected_option_index:
        answers[q.id]?.selected_option_index !== undefined
          ? answers[q.id].selected_option_index
          : null,
      written_answer: answers[q.id]?.written_answer || '',
    }));
    onSubmit({
      answers: formatted,
      time_taken_seconds: elapsedRef.current,
    });
  };

  useEffect(() => {
    const timer = setInterval(() => {
      elapsedRef.current += 1;
      setSecondsLeft((prev) => {
        if (prev <= 1) {
          clearInterval(timer);
          doSubmit();
          return 0;
        }
        return prev - 1;
      });
    }, 1000);
    return () => clearInterval(timer);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const currentQ = questions[currentIdx];
  const answeredCount = questions.filter((q) => {
    const a = answers[q.id];
    if (!a) return false;
    return q.question_type === 'mcq'
      ? a.selected_option_index !== undefined && a.selected_option_index !== null
      : Boolean((a.written_answer || '').trim());
  }).length;
  const markedCount = Object.values(marked).filter(Boolean).length;
  const progressPct = questions.length ? Math.round((answeredCount / questions.length) * 100) : 0;

  const setMcqAnswer = (qid, idx) => {
    setAnswers((prev) => ({
      ...prev,
      [qid]: { ...(prev[qid] || {}), selected_option_index: idx },
    }));
  };

  const setShortAnswer = (qid, text) => {
    setAnswers((prev) => ({
      ...prev,
      [qid]: { ...(prev[qid] || {}), written_answer: text },
    }));
  };

  const toggleMark = (qid) => {
    setMarked((prev) => ({ ...prev, [qid]: !prev[qid] }));
  };

  if (!currentQ) {
    return (
      <div className="empty-box">
        No questions available for this quiz yet.
        <div style={{ marginTop: 14 }}>
          <button type="button" className="btn-secondary" onClick={onCancel}>Go Back</button>
        </div>
      </div>
    );
  }

  const letters = ['A', 'B', 'C', 'D', 'E'];
  const curAns = answers[currentQ.id] || {};

  return (
    <div>
      {/* Top Bar */}
      <div className="runner-topbar">
        <div>
          <div style={{ display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
            <span className="mini-tag amber">{quiz.subject_code}</span>
            <span className="mini-tag">{quiz.exam_type === 'exam' ? 'Subject-Wise Exam' : 'Active Quiz'}</span>
            {studentProfile.rollNumber && <span className="mini-tag blue">{studentProfile.rollNumber}</span>}
          </div>
          <h2 style={{ margin: '6px 0 0', fontSize: 19, fontWeight: 800 }}>{quiz.title}</h2>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <div className={`timer-badge ${secondsLeft <= 60 ? 'urgent' : ''}`}>
            <Clock size={16} />
            {formatDuration(secondsLeft)}
          </div>
          <button type="button" className="btn-ghost" onClick={onCancel} disabled={submitting}>
            Exit
          </button>
        </div>
      </div>

      {/* Main Split Layout */}
      <div className="runner-layout">
        <div className="panel" style={{ padding: 28 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 10, flexWrap: 'wrap', marginBottom: 14 }}>
            <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
              <span className="unit-pill">QUESTION {currentIdx + 1} OF {questions.length}</span>
              <span className="mini-tag">Unit {currentQ.unit_number}</span>
              <span className="mini-tag amber">{currentQ.marks} Mark{currentQ.marks === 1 ? '' : 's'}</span>
            </div>

            <button
              type="button"
              className={`chip-btn ${marked[currentQ.id] ? 'active' : ''}`}
              onClick={() => toggleMark(currentQ.id)}
              style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}
            >
              <Flag size={13} />
              {marked[currentQ.id] ? 'Marked' : 'Mark for Review'}
            </button>
          </div>

          <h3 style={{ margin: '10px 0 4px', fontSize: 19, lineHeight: 1.45, fontWeight: 700 }}>
            {currentQ.text}
          </h3>

          {currentQ.question_type === 'mcq' ? (
            <div className="option-list">
              {(currentQ.options || []).map((opt, idx) => {
                const isSel = curAns.selected_option_index === idx;
                return (
                  <button
                    key={idx}
                    type="button"
                    className={`option-btn ${isSel ? 'selected' : ''}`}
                    onClick={() => setMcqAnswer(currentQ.id, idx)}
                  >
                    <span className="option-letter">{letters[idx] || idx + 1}</span>
                    <span>{opt}</span>
                  </button>
                );
              })}
            </div>
          ) : (
            <div style={{ marginTop: 18 }}>
              <label style={{ display: 'block', fontSize: 12.5, fontWeight: 700, color: 'var(--text-secondary)', marginBottom: 8 }}>
                Write your descriptive answer (AI will evaluate key concepts &amp; generate a model summary):
              </label>
              <textarea
                className="textarea-input"
                rows={7}
                placeholder="Type your answer covering definitions, steps, examples, and comparisons…"
                value={curAns.written_answer || ''}
                onChange={(e) => setShortAnswer(currentQ.id, e.target.value)}
              />
              <div style={{ marginTop: 6, fontSize: 12, color: 'var(--text-muted)' }}>
                {(curAns.written_answer || '').trim().split(/\s+/).filter(Boolean).length} words typed
              </div>
            </div>
          )}

          {/* Footer Navigation */}
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: 26, paddingTop: 18, borderTop: 1, borderTopStyle: 'solid', borderTopColor: 'var(--border)', gap: 12, flexWrap: 'wrap' }}>
            <button
              type="button"
              className="btn-secondary"
              disabled={currentIdx === 0}
              onClick={() => setCurrentIdx((i) => Math.max(0, i - 1))}
            >
              <ArrowLeft size={15} />
              Previous
            </button>

            <div style={{ display: 'flex', gap: 10 }}>
              {currentIdx < questions.length - 1 ? (
                <button
                  type="button"
                  className="btn-primary"
                  onClick={() => setCurrentIdx((i) => Math.min(questions.length - 1, i + 1))}
                >
                  Next Question
                  <ArrowRight size={15} />
                </button>
              ) : (
                <button
                  type="button"
                  className="btn-primary"
                  disabled={submitting}
                  onClick={() => setConfirmOpen(true)}
                >
                  <Send size={15} />
                  {submitting ? 'Generating AI Summary…' : 'Submit & Generate AI Summary'}
                </button>
              )}
            </div>
          </div>
        </div>

        {/* Side Palette */}
        <aside className="panel" style={{ padding: 20 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
            <strong style={{ fontSize: 14 }}>Question Palette</strong>
            <span style={{ fontSize: 12.5, fontWeight: 700, color: 'var(--amber-dark)' }}>{progressPct}% done</span>
          </div>
          <div className="progress-track">
            <div className="progress-fill" style={{ width: `${progressPct}%` }} />
          </div>

          <div className="palette-grid">
            {questions.map((q, idx) => {
              const a = answers[q.id];
              const isAns = a && (q.question_type === 'mcq' ? a.selected_option_index != null : Boolean((a.written_answer || '').trim()));
              const cls = [
                'palette-btn',
                idx === currentIdx ? 'current' : '',
                marked[q.id] ? 'marked' : isAns ? 'answered' : '',
              ].join(' ');
              return (
                <button key={q.id} type="button" className={cls} onClick={() => setCurrentIdx(idx)}>
                  {idx + 1}
                </button>
              );
            })}
          </div>

          <div style={{ display: 'flex', flexDirection: 'column', gap: 6, fontSize: 12, color: 'var(--text-muted)', marginBottom: 18 }}>
            <span><CheckCircle2 size={13} color="var(--green)" style={{ verticalAlign: 'middle', marginRight: 5 }} /> Answered: {answeredCount}/{questions.length}</span>
            <span><Flag size={13} color="var(--purple)" style={{ verticalAlign: 'middle', marginRight: 5 }} /> Marked for review: {markedCount}</span>
          </div>

          <button
            type="button"
            className="btn-primary"
            style={{ width: '100%' }}
            disabled={submitting}
            onClick={() => setConfirmOpen(true)}
          >
            <Send size={15} />
            {submitting ? 'Evaluating with AI…' : 'Submit Assessment'}
          </button>
        </aside>
      </div>

      {/* Confirm Submit Modal */}
      {confirmOpen && (
        <div className="modal-backdrop">
          <div className="modal-card">
            <h3 style={{ margin: '0 0 8px', fontSize: 20, fontWeight: 800 }}>Submit &amp; Generate AI Summary?</h3>
            <p style={{ margin: '0 0 18px', fontSize: 14, color: 'var(--text-secondary)', lineHeight: 1.55 }}>
              You have answered <strong>{answeredCount}</strong> of <strong>{questions.length}</strong> questions
              ({questions.length - answeredCount} unanswered). Once submitted, Django &amp; Gemini AI will grade your exam
              and summarize every answer for revision.
            </p>
            <div style={{ display: 'flex', gap: 10, justifyContent: 'flex-end' }}>
              <button type="button" className="btn-secondary" onClick={() => setConfirmOpen(false)}>
                Keep Reviewing
              </button>
              <button type="button" className="btn-primary" disabled={submitting} onClick={doSubmit}>
                {submitting ? 'Submitting…' : 'Confirm & Submit'}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
