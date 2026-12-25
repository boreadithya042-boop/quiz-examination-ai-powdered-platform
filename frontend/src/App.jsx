import React, { useEffect, useState } from 'react';
import { Sparkles } from 'lucide-react';
import { api } from './api/client';
import { Header } from './components/Header';
import { Footer } from './components/Footer';
import { HomeView } from './components/HomeView';
import { DepartmentView } from './components/DepartmentView';
import { SemesterView } from './components/SemesterView';
import { SubjectView } from './components/SubjectView';
import { SubjectDetailView } from './components/SubjectDetailView';
import { QuizExamRunner } from './components/QuizExamRunner';
import { ResultSummaryView } from './components/ResultSummaryView';
import { DashboardView } from './components/DashboardView';
import { AiChatbotDrawer } from './components/AiChatbotDrawer';

export default function App() {
  // Navigation state: home | branches | semesters | subjects | subject-detail | runner | result | dashboard
  const [view, setView] = useState('home');

  const [colleges, setColleges] = useState([]);
  const [branches, setBranches] = useState([]);
  const [semesters, setSemesters] = useState([]);
  const [subjects, setSubjects] = useState([]);

  const [selectedCollege, setSelectedCollege] = useState(null);
  const [selectedBranch, setSelectedBranch] = useState(null);
  const [selectedSemester, setSelectedSemester] = useState(null);
  const [selectedSubject, setSelectedSubject] = useState(null);
  const [subjectDetail, setSubjectDetail] = useState(null);
  const [activeQuiz, setActiveQuiz] = useState(null);
  const [activeAttempt, setActiveAttempt] = useState(null);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [submittingQuiz, setSubmittingQuiz] = useState(false);
  const [regeneratingAI, setRegeneratingAI] = useState(false);

  const [studentProfile, setStudentProfile] = useState(() => {
    try {
      const saved = localStorage.getItem('exam_babe_student');
      return saved ? JSON.parse(saved) : { name: '', rollNumber: '' };
    } catch {
      return { name: '', rollNumber: '' };
    }
  });

  const [chatOpen, setChatOpen] = useState(false);
  const [chatInitialPrompt, setChatInitialPrompt] = useState('');

  useEffect(() => {
    localStorage.setItem('exam_babe_student', JSON.stringify(studentProfile));
  }, [studentProfile]);

  useEffect(() => {
    setLoading(true);
    setError('');
    api.getColleges()
      .then((data) => setColleges(data))
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  const handleGoHome = () => {
    setView('home');
    setSelectedCollege(null);
    setSelectedBranch(null);
    setSelectedSemester(null);
    setSelectedSubject(null);
    setSubjectDetail(null);
    setActiveQuiz(null);
    setActiveAttempt(null);
    setError('');
  };

  const handleSelectCollege = async (college) => {
    setSelectedCollege(college);
    setSelectedBranch(null);
    setSelectedSemester(null);
    setSelectedSubject(null);
    setView('branches');
    setLoading(true);
    setError('');
    try {
      const res = await api.getBranches(college.code);
      setBranches(res.branches || []);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleSelectBranch = async (branch) => {
    setSelectedBranch(branch);
    setSelectedSemester(null);
    setSelectedSubject(null);
    setView('semesters');
    setLoading(true);
    setError('');
    try {
      const data = await api.getSemesters(branch.code);
      setSemesters(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleSelectSemester = async (semester) => {
    setSelectedSemester(semester);
    setSelectedSubject(null);
    setView('subjects');
    setLoading(true);
    setError('');
    try {
      const data = await api.getSubjects({
        branch: selectedBranch?.code,
        semester: semester.number,
      });
      setSubjects(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleSelectSubject = async (subject) => {
    setSelectedSubject(subject);
    setView('subject-detail');
    setLoading(true);
    setError('');
    try {
      const data = await api.getSubjectDetail(subject.id, studentProfile.rollNumber);
      setSubjectDetail(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleStartQuiz = async (quizSummary) => {
    setLoading(true);
    setError('');
    try {
      const fullQuiz = await api.getQuizDetail(quizSummary.id);
      setActiveQuiz(fullQuiz);
      setView('runner');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmitQuiz = async ({ answers, time_taken_seconds }) => {
    if (!activeQuiz) return;
    setSubmittingQuiz(true);
    try {
      const attempt = await api.submitQuiz(activeQuiz.id, {
        answers,
        time_taken_seconds,
        student_name: studentProfile.name.trim() || 'Guest Student',
        roll_number: studentProfile.rollNumber.trim().toUpperCase(),
        college_code: selectedCollege?.code || 'GNITC',
      });
      setActiveAttempt(attempt);
      setView('result');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    } catch (err) {
      alert(`Submission failed: ${err.message}`);
    } finally {
      setSubmittingQuiz(false);
    }
  };

  const handleOpenAttempt = async (attemptId) => {
    setLoading(true);
    setError('');
    try {
      const attempt = await api.getAttempt(attemptId);
      setActiveAttempt(attempt);
      setView('result');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleRegenerateAI = async () => {
    if (!activeAttempt) return;
    setRegeneratingAI(true);
    try {
      const updated = await api.regenerateAttemptAI(activeAttempt.id);
      setActiveAttempt(updated);
    } catch (err) {
      alert(`AI refresh failed: ${err.message}`);
    } finally {
      setRegeneratingAI(false);
    }
  };

  const handleAskAI = (promptText = '') => {
    setChatInitialPrompt(promptText);
    setChatOpen(true);
  };

  const aiContext = {
    college: selectedCollege?.code || '',
    branch: selectedBranch?.code || activeAttempt?.branch_code || '',
    semester: selectedSemester?.number || activeAttempt?.semester_number || '',
    subject_code: selectedSubject?.code || activeAttempt?.subject_code || '',
    subject_title: selectedSubject?.title || activeAttempt?.subject_title || '',
  };

  return (
    <div className="app-shell">
      <Header
        college={selectedCollege}
        branch={selectedBranch}
        semester={selectedSemester}
        subject={selectedSubject}
        view={view}
        onGoHome={handleGoHome}
        onGoBranches={() => selectedCollege && setView('branches')}
        onGoSemesters={() => selectedBranch && setView('semesters')}
        onGoSubjects={() => selectedSemester && setView('subjects')}
        onGoSubjectDetail={() => selectedSubject && setView('subject-detail')}
        onOpenDashboard={() => setView('dashboard')}
        onOpenAI={() => handleAskAI('')}
      />

      <main className="main-content">
        {view === 'home' && (
          <HomeView
            colleges={colleges}
            loading={loading}
            error={error}
            onSelectCollege={handleSelectCollege}
          />
        )}

        {view === 'branches' && (
          <DepartmentView
            college={selectedCollege}
            branches={branches}
            loading={loading}
            error={error}
            onSelectBranch={handleSelectBranch}
          />
        )}

        {view === 'semesters' && (
          <SemesterView
            branch={selectedBranch}
            semesters={semesters}
            loading={loading}
            error={error}
            onSelectSemester={handleSelectSemester}
          />
        )}

        {view === 'subjects' && (
          <SubjectView
            semester={selectedSemester}
            subjects={subjects}
            loading={loading}
            error={error}
            onSelectSubject={handleSelectSubject}
          />
        )}

        {view === 'subject-detail' && (
          <SubjectDetailView
            detail={subjectDetail}
            loading={loading}
            error={error}
            studentProfile={studentProfile}
            onUpdateProfile={setStudentProfile}
            onStartQuiz={handleStartQuiz}
            onOpenAttempt={handleOpenAttempt}
            onAskAI={handleAskAI}
          />
        )}

        {view === 'runner' && (
          <QuizExamRunner
            quiz={activeQuiz}
            studentProfile={studentProfile}
            onCancel={() => setView('subject-detail')}
            onSubmit={handleSubmitQuiz}
            submitting={submittingQuiz}
          />
        )}

        {view === 'result' && (
          <ResultSummaryView
            attempt={activeAttempt}
            onBackToSubject={() => {
              if (selectedSubject) {
                handleSelectSubject(selectedSubject);
              } else {
                setView('dashboard');
              }
            }}
            onOpenDashboard={() => setView('dashboard')}
            onRegenerateAI={handleRegenerateAI}
            regenerating={regeneratingAI}
            onAskAI={handleAskAI}
          />
        )}

        {view === 'dashboard' && (
          <DashboardView
            colleges={colleges}
            studentProfile={studentProfile}
            onOpenAttempt={handleOpenAttempt}
          />
        )}
      </main>

      <Footer />

      {/* Floating Gemini AI Chatbot Button */}
      {!chatOpen && view !== 'runner' && (
        <button type="button" className="chat-fab" onClick={() => handleAskAI('')}>
          <Sparkles size={16} color="#FDE68A" />
          Ask Gemini AI
        </button>
      )}

      <AiChatbotDrawer
        open={chatOpen}
        onClose={() => setChatOpen(false)}
        context={aiContext}
        initialPrompt={chatInitialPrompt}
        onConsumedPrompt={() => setChatInitialPrompt('')}
      />
    </div>
  );
}
