const BASE = import.meta.env.VITE_API_BASE_URL || '/api';

async function request(path, options = {}) {
  const res = await fetch(`${BASE}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(options.headers || {}),
    },
    ...options,
  });
  if (!res.ok) {
    let msg = `API error (${res.status})`;
    try {
      const data = await res.json();
      msg = data.detail || data.message || msg;
    } catch {
      // ignore json parse error
    }
    throw new Error(msg);
  }
  return res.json();
}

export const api = {
  health: () => request('/health/'),
  getColleges: () => request('/colleges/'),
  getBranches: (collegeCode) => request(`/colleges/${encodeURIComponent(collegeCode)}/branches/`),
  getSemesters: (branchCode) =>
    request(`/semesters/${branchCode ? `?branch=${encodeURIComponent(branchCode)}` : ''}`),
  getSubjects: ({ branch, semester, search, category } = {}) => {
    const p = new URLSearchParams();
    if (branch) p.set('branch', branch);
    if (semester) p.set('semester', String(semester));
    if (search) p.set('search', search);
    if (category && category !== 'All') p.set('category', category);
    return request(`/subjects/?${p.toString()}`);
  },
  getSubjectDetail: (id, rollNumber = '') => {
    const q = rollNumber ? `?roll_number=${encodeURIComponent(rollNumber)}` : '';
    return request(`/subjects/${id}/${q}`);
  },
  getQuizDetail: (id) => request(`/quizzes/${id}/`),
  submitQuiz: (id, payload) =>
    request(`/quizzes/${id}/submit/`, {
      method: 'POST',
      body: JSON.stringify(payload),
    }),
  getAttempt: (id) => request(`/attempts/${id}/`),
  regenerateAttemptAI: (id) =>
    request(`/attempts/${id}/regenerate-ai/`, { method: 'POST' }),
  getQuestionBankAISummary: (id) =>
    request(`/questions/${id}/ai-summary/`, { method: 'POST' }),
  getDashboard: ({ college, branch, semester, roll_number, include_samples } = {}) => {
    const p = new URLSearchParams();
    if (college) p.set('college', college);
    if (branch) p.set('branch', branch);
    if (semester) p.set('semester', String(semester));
    if (roll_number) p.set('roll_number', roll_number);
    if (include_samples === false) p.set('include_samples', 'false');
    return request(`/dashboard/?${p.toString()}`);
  },
  getDashboardInsights: (metrics) =>
    request('/dashboard/ai-insights/', {
      method: 'POST',
      body: JSON.stringify(metrics),
    }),
  getChatHistory: (sessionId) =>
    request(`/ai/chat/?session_id=${encodeURIComponent(sessionId)}`),
  sendChat: (payload) =>
    request('/ai/chat/', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),
};
