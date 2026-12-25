import React, { useEffect, useRef, useState } from 'react';
import { Send, Sparkles, X } from 'lucide-react';
import { api } from '../api/client';
import { getOrCreateSessionId, SimpleMarkdown } from '../utils/helpers';

export function AiChatbotDrawer({ open, onClose, context, initialPrompt, onConsumedPrompt }) {
  const [sessionId] = useState(() => getOrCreateSessionId());
  const [messages, setMessages] = useState([]);
  const [geminiConfigured, setGeminiConfigured] = useState(false);
  const [input, setInput] = useState('');
  const [sending, setSending] = useState(false);
  const endRef = useRef(null);

  useEffect(() => {
    if (!open) return;
    api.getChatHistory(sessionId)
      .then((res) => {
        setGeminiConfigured(Boolean(res.gemini_configured));
        if (res.messages?.length) {
          setMessages(res.messages);
        } else {
          setMessages([{
            id: 'welcome',
            role: 'assistant',
            provider: res.gemini_configured ? 'gemini' : 'fallback',
            content:
              "Hey! I'm **Exam Babe AI** — your JNTUH R22 study buddy.\n\nAsk me to **summarize any unit**, generate **important 5/10-mark exam questions**, or explain concepts simply for last-minute revision!",
          }]);
        }
      })
      .catch(() => {});
  }, [open, sessionId]);

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, sending]);

  const sendMessage = async (textOverride) => {
    const text = (textOverride ?? input).trim();
    if (!text || sending) return;
    setInput('');
    const tempId = `tmp-${Date.now()}`;
    setMessages((prev) => [...prev, { id: tempId, role: 'user', content: text }]);
    setSending(true);
    try {
      const res = await api.sendChat({
        session_id: sessionId,
        message: text,
        context: context || {},
      });
      setGeminiConfigured(Boolean(res.gemini_configured));
      setMessages((prev) => [
        ...prev.filter((m) => m.id !== tempId),
        res.user_message,
        res.assistant_message,
      ]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        { id: `err-${Date.now()}`, role: 'assistant', content: `Oops, could not reach AI API: ${err.message}` },
      ]);
    } finally {
      setSending(false);
    }
  };

  useEffect(() => {
    if (open && initialPrompt) {
      sendMessage(initialPrompt);
      onConsumedPrompt?.();
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open, initialPrompt]);

  if (!open) return null;

  const ctxChips = [
    context?.subject_title ? `Summarize Unit 1 of ${context.subject_title}` : 'Summarize Unit 1',
    'Top important 10-mark questions',
    'Last-minute revision cheat sheet',
  ];

  return (
    <div className="drawer-backdrop" onClick={onClose}>
      <div className="chat-drawer" onClick={(e) => e.stopPropagation()}>
        <div className="chat-head">
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <div className="card-icon-badge sm" style={{ background: 'var(--amber-pill-bg)', color: 'var(--amber-dark)' }}>
              <Sparkles size={17} />
            </div>
            <div>
              <div style={{ fontWeight: 800, fontSize: 15 }}>Gemini AI Study Tutor</div>
              <div style={{ fontSize: 11.5, color: geminiConfigured ? 'var(--green)' : 'var(--amber-dark)', fontWeight: 600 }}>
                {geminiConfigured ? '● Gemini API Live' : '● Smart Tutor Mode (add GEMINI_API_KEY)'}
              </div>
            </div>
          </div>
          <button type="button" className="btn-ghost" onClick={onClose} aria-label="Close AI Tutor">
            <X size={18} />
          </button>
        </div>

        {(context?.college || context?.branch || context?.subject_title) && (
          <div className="chat-context-bar">
            <Sparkles size={12} />
            Context: {[context.college, context.branch, context.semester ? `Sem ${context.semester}` : '', context.subject_code || context.subject_title].filter(Boolean).join(' › ')}
          </div>
        )}

        <div className="chat-messages">
          {messages.map((m) => (
            <div key={m.id} className={`chat-bubble ${m.role}`}>
              {m.role === 'assistant' ? <SimpleMarkdown text={m.content} /> : m.content}
            </div>
          ))}
          {sending && (
            <div className="chat-bubble assistant" style={{ color: 'var(--text-muted)' }}>
              Thinking…
            </div>
          )}
          <div ref={endRef} />
        </div>

        <div className="chat-chips">
          {ctxChips.map((chip) => (
            <button
              key={chip}
              type="button"
              className="chip-btn"
              style={{ fontSize: 11.5, padding: '5px 10px' }}
              onClick={() => sendMessage(chip)}
            >
              {chip}
            </button>
          ))}
        </div>

        <form
          className="chat-input-row"
          onSubmit={(e) => {
            e.preventDefault();
            sendMessage();
          }}
        >
          <input
            type="text"
            className="text-input"
            placeholder="Ask any JNTUH R22 doubt…"
            value={input}
            onChange={(e) => setInput(e.target.value)}
          />
          <button type="submit" className="btn-primary" disabled={sending || !input.trim()} style={{ padding: '9px 14px' }}>
            <Send size={15} />
          </button>
        </form>
      </div>
    </div>
  );
}
