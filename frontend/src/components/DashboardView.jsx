import React, { useEffect, useState } from 'react';
import {
  Area, AreaChart, Bar, BarChart, CartesianGrid, Cell, Pie, PieChart,
  ResponsiveContainer, Tooltip, XAxis, YAxis,
} from 'recharts';
import { Award, CheckCircle2, Sparkles, Target, TrendingUp } from 'lucide-react';
import { api } from '../api/client';
import { formatShortDate } from '../utils/helpers';

export function DashboardView({ colleges, studentProfile, onOpenAttempt }) {
  const [filters, setFilters] = useState({
    college: '',
    branch: '',
    semester: '',
    roll_number: studentProfile.rollNumber || '',
    include_samples: true,
  });
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [insights, setInsights] = useState(null);
  const [loadingInsights, setLoadingInsights] = useState(false);

  const loadDashboard = async (f) => {
    setLoading(true);
    setError('');
    try {
      const res = await api.getDashboard(f);
      setData(res);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadDashboard(filters);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [filters.college, filters.branch, filters.semester, filters.include_samples]);

  const handleGenerateInsights = async () => {
    if (!data?.kpis) return;
    setLoadingInsights(true);
    try {
      const res = await api.getDashboardInsights(data.kpis);
      setInsights(res);
    } catch (err) {
      setInsights({ headline: 'AI Coach Unavailable', summary: err.message, strengths: [], focus_areas: [] });
    } finally {
      setLoadingInsights(false);
    }
  };

  const branches = ['CSE', 'ECE', 'EEE', 'IT', 'CSM', 'CSD', 'ME', 'CE'];
  const kpis = data?.kpis || {};

  return (
    <div>
      <div className="section-header-row" style={{ marginBottom: 20 }}>
        <div>
          <span className="mini-tag amber" style={{ marginBottom: 8 }}>Analytics &amp; Insights</span>
          <h1 style={{ margin: '6px 0 4px', fontSize: 28, fontWeight: 800 }}>Student Performance Dashboard</h1>
          <p style={{ margin: 0, fontSize: 13.5, color: 'var(--text-muted)' }}>
            Track quiz accuracy, subject mastery, JNTUH R22 grades, and AI revision insights across colleges &amp; branches.
          </p>
        </div>

        <button
          type="button"
          className="btn-primary"
          disabled={loadingInsights || !data}
          onClick={handleGenerateInsights}
        >
          <Sparkles size={15} />
          {loadingInsights ? 'Analyzing…' : 'Get AI Coach Insights'}
        </button>
      </div>

      {/* Filters */}
      <div className="panel" style={{ padding: '14px 18px', marginBottom: 22 }}>
        <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap', alignItems: 'center' }}>
          <select
            className="select-input"
            style={{ width: 145 }}
            value={filters.college}
            onChange={(e) => setFilters((p) => ({ ...p, college: e.target.value }))}
          >
            <option value="">All Colleges</option>
            {colleges.map((c) => <option key={c.id} value={c.code}>{c.code}</option>)}
          </select>

          <select
            className="select-input"
            style={{ width: 135 }}
            value={filters.branch}
            onChange={(e) => setFilters((p) => ({ ...p, branch: e.target.value }))}
          >
            <option value="">All Branches</option>
            {branches.map((b) => <option key={b} value={b}>{b}</option>)}
          </select>

          <select
            className="select-input"
            style={{ width: 145 }}
            value={filters.semester}
            onChange={(e) => setFilters((p) => ({ ...p, semester: e.target.value }))}
          >
            <option value="">All Semesters</option>
            {[1, 2, 3, 4, 5, 6, 7, 8].map((n) => <option key={n} value={n}>Semester {n}</option>)}
          </select>

          <input
            type="text"
            className="text-input"
            style={{ width: 190 }}
            placeholder="Filter Roll No…"
            value={filters.roll_number}
            onChange={(e) => setFilters((p) => ({ ...p, roll_number: e.target.value.toUpperCase() }))}
          />

          <button type="button" className="btn-secondary" style={{ padding: '8px 14px' }} onClick={() => loadDashboard(filters)}>
            Apply
          </button>

          <label style={{ display: 'inline-flex', alignItems: 'center', gap: 6, fontSize: 12.5, color: 'var(--text-secondary)', marginLeft: 'auto', cursor: 'pointer' }}>
            <input
              type="checkbox"
              checked={filters.include_samples}
              onChange={(e) => setFilters((p) => ({ ...p, include_samples: e.target.checked }))}
            />
            Include sample cohort data
          </label>
        </div>
      </div>

      {/* AI Coach Insights Card */}
      {insights && (
        <div className="ai-hero-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 8 }}>
            <h3 style={{ margin: 0, fontSize: 17, fontWeight: 800, display: 'inline-flex', alignItems: 'center', gap: 7 }}>
              <Sparkles size={17} color="var(--amber)" />
              {insights.headline}
            </h3>
            <span className={`mini-tag ${insights.provider === 'gemini' ? 'green' : 'amber'}`}>
              {insights.provider === 'gemini' ? 'Gemini AI Live' : 'Smart Coach'}
            </span>
          </div>
          <p style={{ margin: '8px 0 0', fontSize: 14, lineHeight: 1.55 }}>{insights.summary}</p>
          <div className="ai-grid">
            <div className="ai-subcard">
              <h4>Key Strengths</h4>
              <ul>{(insights.strengths || []).map((s, i) => <li key={i}>{s}</li>)}</ul>
            </div>
            <div className="ai-subcard">
              <h4>Next Focus Areas</h4>
              <ul>{(insights.focus_areas || []).map((s, i) => <li key={i}>{s}</li>)}</ul>
            </div>
          </div>
          {insights.next_action && (
            <p style={{ margin: '12px 0 0', fontSize: 13, fontWeight: 700, color: 'var(--amber-dark)' }}>
              → Recommended next step: {insights.next_action}
            </p>
          )}
        </div>
      )}

      {loading && (
        <div className="loading-box">
          <div className="spinner" />
          <p style={{ marginTop: 12 }}>Calculating performance metrics…</p>
        </div>
      )}

      {error && <div className="empty-box" style={{ color: 'var(--red)' }}>{error}</div>}

      {!loading && !error && data && (
        <>
          {/* KPI Cards */}
          <div className="kpi-grid">
            <div className="kpi-card">
              <div className="kpi-label">Total Attempts <Target size={15} color="var(--amber)" /></div>
              <div className="kpi-value">{kpis.total_attempts}</div>
              <div className="kpi-foot">{kpis.total_questions_solved} questions answered</div>
            </div>
            <div className="kpi-card">
              <div className="kpi-label">Average Score <TrendingUp size={15} color="var(--blue)" /></div>
              <div className="kpi-value">{kpis.average_score}%</div>
              <div className="kpi-foot">Highest: {kpis.highest_score}%</div>
            </div>
            <div className="kpi-card">
              <div className="kpi-label">Pass Rate <CheckCircle2 size={15} color="var(--green)" /></div>
              <div className="kpi-value" style={{ color: 'var(--green)' }}>{kpis.pass_rate}%</div>
              <div className="kpi-foot">JNTUH R22 ≥ 40% pass bar</div>
            </div>
            <div className="kpi-card">
              <div className="kpi-label">Top Subject <Award size={15} color="var(--purple)" /></div>
              <div className="kpi-value" style={{ fontSize: 18, lineHeight: 1.25 }}>
                {kpis.best_subject || '—'}
              </div>
              <div className="kpi-foot">Focus next: {kpis.weakest_subject || '—'}</div>
            </div>
          </div>

          {/* Charts Row 1 */}
          <div className="charts-grid">
            <div className="panel">
              <div className="panel-header">
                <div>
                  <h3 className="panel-title">Score Trend Over Time</h3>
                  <p className="panel-sub">Recent quiz &amp; exam percentages</p>
                </div>
              </div>
              <div style={{ width: '100%', height: 260 }}>
                <ResponsiveContainer>
                  <AreaChart data={data.trend}>
                    <defs>
                      <linearGradient id="scoreGrad" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#B47B2B" stopOpacity={0.32} />
                        <stop offset="95%" stopColor="#B47B2B" stopOpacity={0.02} />
                      </linearGradient>
                    </defs>
                    <CartesianGrid strokeDasharray="3 3" stroke="#EFE9DD" />
                    <XAxis dataKey="label" tick={{ fontSize: 11, fill: '#8B8175' }} />
                    <YAxis domain={[0, 100]} tick={{ fontSize: 11, fill: '#8B8175' }} unit="%" />
                    <Tooltip
                      contentStyle={{ background: '#FFF', border: '1px solid #EADABA', borderRadius: 12, fontSize: 12 }}
                      formatter={(val) => [`${val}%`, 'Score']}
                    />
                    <Area type="monotone" dataKey="percentage" stroke="#B47B2B" strokeWidth={2.5} fill="url(#scoreGrad)" />
                  </AreaChart>
                </ResponsiveContainer>
              </div>
            </div>

            <div className="panel">
              <div className="panel-header">
                <div>
                  <h3 className="panel-title">Subject-Wise Performance</h3>
                  <p className="panel-sub">Average percentage per subject</p>
                </div>
              </div>
              <div style={{ width: '100%', height: 260 }}>
                <ResponsiveContainer>
                  <BarChart data={data.subject_performance} layout="vertical" margin={{ left: 10 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#EFE9DD" />
                    <XAxis type="number" domain={[0, 100]} tick={{ fontSize: 11, fill: '#8B8175' }} unit="%" />
                    <YAxis type="category" dataKey="short_title" width={120} tick={{ fontSize: 11, fill: '#57534E' }} />
                    <Tooltip
                      contentStyle={{ background: '#FFF', border: '1px solid #EADABA', borderRadius: 12, fontSize: 12 }}
                      formatter={(val) => [`${val}%`, 'Average']}
                    />
                    <Bar dataKey="average" radius={[0, 8, 8, 0]}>
                      {data.subject_performance.map((entry, idx) => (
                        <Cell key={idx} fill={entry.average >= 80 ? '#16A34A' : entry.average >= 60 ? '#B47B2B' : '#DC2626'} />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>

          {/* Charts Row 2 */}
          <div className="charts-grid">
            <div className="panel">
              <div className="panel-header">
                <div>
                  <h3 className="panel-title">Answer Accuracy Breakdown</h3>
                  <p className="panel-sub">Correct vs incorrect vs skipped questions</p>
                </div>
              </div>
              <div style={{ width: '100%', height: 235 }}>
                <ResponsiveContainer>
                  <PieChart>
                    <Pie
                      data={data.accuracy_breakdown.filter((x) => x.value > 0)}
                      dataKey="value"
                      nameKey="name"
                      cx="50%"
                      cy="50%"
                      innerRadius={56}
                      outerRadius={88}
                      paddingAngle={3}
                    >
                      {data.accuracy_breakdown.filter((x) => x.value > 0).map((entry, idx) => (
                        <Cell key={idx} fill={entry.color} />
                      ))}
                    </Pie>
                    <Tooltip contentStyle={{ background: '#FFF', border: '1px solid #EADABA', borderRadius: 12, fontSize: 12 }} />
                  </PieChart>
                </ResponsiveContainer>
              </div>
              <div style={{ display: 'flex', justifyContent: 'center', gap: 18, fontSize: 12.5, fontWeight: 600 }}>
                {data.accuracy_breakdown.map((item) => (
                  <span key={item.name} style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
                    <span style={{ width: 9, height: 9, borderRadius: '50%', background: item.color }} />
                    {item.name}: {item.value}
                  </span>
                ))}
              </div>
            </div>

            <div className="panel">
              <div className="panel-header">
                <div>
                  <h3 className="panel-title">JNTUH R22 Unit Mastery (U1–U5)</h3>
                  <p className="panel-sub">Aggregate accuracy across syllabus units</p>
                </div>
              </div>
              <div style={{ marginTop: 10 }}>
                {data.unit_mastery.map((u) => (
                  <div key={u.unit_number} className="bar-row">
                    <span className="bar-row-label">{u.unit}</span>
                    <div className="progress-track" style={{ flex: 1 }}>
                      <div
                        className="progress-fill"
                        style={{
                          width: `${u.accuracy}%`,
                          background: u.accuracy >= 75 ? '#16A34A' : u.accuracy >= 50 ? '#B47B2B' : '#DC2626',
                        }}
                      />
                    </div>
                    <span className="bar-row-val">{u.attempted > 0 ? `${Math.round(u.accuracy)}%` : '—'}</span>
                  </div>
                ))}
              </div>

              {data.college_comparison.length > 0 && (
                <div style={{ marginTop: 22, paddingTop: 16, borderTop: '1px solid var(--border)' }}>
                  <div className="section-label" style={{ marginBottom: 10 }}>COLLEGE READINESS AVERAGE</div>
                  <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
                    {data.college_comparison.map((c) => (
                      <span key={c.college} className="mini-tag amber" style={{ padding: '5px 11px', fontSize: 12 }}>
                        {c.college}: {c.average}% ({c.attempts})
                      </span>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* Recent Attempts Table */}
          <div className="panel">
            <div className="panel-header">
              <div>
                <h3 className="panel-title">Recent Quiz &amp; Examination History</h3>
                <p className="panel-sub">Click any attempt row to reopen its complete AI answer summary report</p>
              </div>
            </div>
            {data.recent_attempts.length === 0 ? (
              <p style={{ color: 'var(--text-muted)', fontSize: 13 }}>No matching attempts found.</p>
            ) : (
              <div className="table-wrap">
                <table className="data-table">
                  <thead>
                    <tr>
                      <th>Student</th>
                      <th>College / Branch</th>
                      <th>Subject</th>
                      <th>Assessment</th>
                      <th>Score</th>
                      <th>Grade</th>
                      <th>Date</th>
                    </tr>
                  </thead>
                  <tbody>
                    {data.recent_attempts.map((a) => (
                      <tr key={a.id} onClick={() => onOpenAttempt(a.id)}>
                        <td>
                          <strong style={{ color: 'var(--text-primary)' }}>{a.student_name}</strong>
                          <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>
                            {a.roll_number || 'Guest'} {a.is_sample ? '· sample' : ''}
                          </div>
                        </td>
                        <td>{a.college_code} · {a.branch_code}</td>
                        <td>
                          <strong>{a.subject_title}</strong>
                          <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>{a.subject_code}</div>
                        </td>
                        <td>{a.exam_type === 'exam' ? 'Exam' : 'Quiz'}</td>
                        <td><strong>{Math.round(a.percentage)}%</strong> ({a.score_obtained}/{a.total_marks})</td>
                        <td><span className={`mini-tag ${a.passed ? 'green' : 'red'}`}>{a.grade}</span></td>
                        <td>{formatShortDate(a.submitted_at)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </div>
        </>
      )}
    </div>
  );
}
