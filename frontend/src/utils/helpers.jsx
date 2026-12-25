import React from 'react';
import {
  Activity, Award, BarChart3, BookOpen, Brain, Building2, Cloud, Code2,
  Cog, Compass, Cpu, Database, FlaskConical, GitBranch, Globe, GraduationCap,
  Infinity as InfinityIcon, Landmark, Laptop, Layers, Lock, MessageSquare,
  Radio, Repeat, School, Server, Settings, Shield, Sigma, Sliders, Sparkles,
  Terminal, TrendingUp, Users, Zap,
} from 'lucide-react';

const ICON_MAP = {
  activity: Activity,
  award: Award,
  'bar-chart': BarChart3,
  book: BookOpen,
  brain: Brain,
  building: Building2,
  cloud: Cloud,
  code: Code2,
  cog: Cog,
  compass: Compass,
  cpu: Cpu,
  database: Database,
  flask: FlaskConical,
  'git-branch': GitBranch,
  globe: Globe,
  graduation: GraduationCap,
  infinity: InfinityIcon,
  landmark: Landmark,
  laptop: Laptop,
  layers: Layers,
  lock: Lock,
  message: MessageSquare,
  radio: Radio,
  repeat: Repeat,
  school: School,
  server: Server,
  settings: Settings,
  shield: Shield,
  sigma: Sigma,
  sliders: Sliders,
  sparkles: Sparkles,
  terminal: Terminal,
  trending: TrendingUp,
  university: Landmark,
  users: Users,
  zap: Zap,
};

export function DynamicIcon({ name, size = 20, color, strokeWidth = 2 }) {
  const Icon = ICON_MAP[name] || BookOpen;
  return <Icon size={size} color={color} strokeWidth={strokeWidth} />;
}

export function formatDuration(seconds) {
  const s = Math.max(0, Math.floor(seconds || 0));
  const m = Math.floor(s / 60);
  const rem = s % 60;
  return `${String(m).padStart(2, '0')}:${String(rem).padStart(2, '0')}`;
}

export function formatShortDate(iso) {
  if (!iso) return '—';
  const d = new Date(iso);
  return d.toLocaleDateString('en-IN', { day: '2-digit', month: 'short' });
}

export function getOrCreateSessionId() {
  const key = 'exam_babe_chat_session';
  let val = localStorage.getItem(key);
  if (!val) {
    val = `sess_${Math.random().toString(36).slice(2, 11)}_${Date.now()}`;
    localStorage.setItem(key, val);
  }
  return val;
}

/** Lightweight safe markdown renderer for Gemini AI responses & summaries (no innerHTML). */
export function SimpleMarkdown({ text }) {
  if (!text) return null;
  const lines = String(text).split('\n');

  const renderInline = (str, keyPrefix) => {
    const parts = str.split(/(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*|_[^_]+_)/g);
    return parts.map((part, idx) => {
      if (part.startsWith('**') && part.endsWith('**')) {
        return <strong key={`${keyPrefix}-${idx}`}>{part.slice(2, -2)}</strong>;
      }
      if (part.startsWith('`') && part.endsWith('`')) {
        return (
          <code
            key={`${keyPrefix}-${idx}`}
            style={{
              background: '#F4EFE6',
              padding: '1px 5px',
              borderRadius: '4px',
              fontSize: '0.9em',
            }}
          >
            {part.slice(1, -1)}
          </code>
        );
      }
      if ((part.startsWith('*') && part.endsWith('*')) || (part.startsWith('_') && part.endsWith('_'))) {
        return <em key={`${keyPrefix}-${idx}`}>{part.slice(1, -1)}</em>;
      }
      return <React.Fragment key={`${keyPrefix}-${idx}`}>{part}</React.Fragment>;
    });
  };

  const elements = [];
  let listItems = [];

  const flushList = (key) => {
    if (listItems.length > 0) {
      elements.push(<ul key={`ul-${key}`}>{listItems}</ul>);
      listItems = [];
    }
  };

  lines.forEach((rawLine, i) => {
    const line = rawLine.trim();
    if (!line) {
      flushList(i);
      return;
    }
    if (line.startsWith('### ')) {
      flushList(i);
      elements.push(<h3 key={`h3-${i}`}>{renderInline(line.slice(4), `h3-${i}`)}</h3>);
    } else if (line.startsWith('## ')) {
      flushList(i);
      elements.push(<h3 key={`h2-${i}`}>{renderInline(line.slice(3), `h2-${i}`)}</h3>);
    } else if (/^[-*•]\s+/.test(line)) {
      listItems.push(<li key={`li-${i}`}>{renderInline(line.replace(/^[-*•]\s+/, ''), `li-${i}`)}</li>);
    } else if (/^\d+\.\s+/.test(line)) {
      listItems.push(<li key={`oli-${i}`}>{renderInline(line.replace(/^\d+\.\s+/, ''), `oli-${i}`)}</li>);
    } else {
      flushList(i);
      elements.push(<p key={`p-${i}`}>{renderInline(line, `p-${i}`)}</p>);
    }
  });
  flushList('end');

  return <div className="md-prose">{elements}</div>;
}
