import React from 'react';

export function LogoMark({ size = 34 }) {
  return (
    <svg width={size} height={size} viewBox="0 0 40 40" fill="none" aria-hidden="true">
      {/* Stacked colorful notebooks matching screenshot 1 */}
      <rect x="6" y="7" width="19" height="23" rx="3" transform="rotate(-10 6 7)" fill="#4ADE80" />
      <rect x="11" y="6" width="19" height="23" rx="3" transform="rotate(-2 11 6)" fill="#60A5FA" />
      <rect x="14" y="10" width="19" height="23" rx="3" transform="rotate(6 14 10)" fill="#FB7185" />
      <rect x="11" y="12" width="19" height="21" rx="3" fill="#FFFDF7" stroke="#EADABA" strokeWidth="1.2" />
      <path d="M15.5 18H25.5M15.5 22.5H23M15.5 27H20.5" stroke="#B47B2B" strokeWidth="2" strokeLinecap="round" />
    </svg>
  );
}

export function BookBadge({ color = 'green' }) {
  const palette = {
    green: { cover: '#4ADE80', spine: '#16A34A', page: '#DCFCE7' },
    blue: { cover: '#60A5FA', spine: '#2563EB', page: '#DBEAFE' },
    orange: { cover: '#FDBA74', spine: '#EA580C', page: '#FFEDD5' },
    pink: { cover: '#F9A8D4', spine: '#DB2777', page: '#FCE7F3' },
  };
  const p = palette[color] || palette.green;
  return (
    <svg width="26" height="28" viewBox="0 0 26 28" fill="none" aria-hidden="true">
      <rect x="3" y="2" width="20" height="24" rx="3" fill={p.cover} />
      <rect x="3" y="2" width="4.5" height="24" rx="2" fill={p.spine} />
      <rect x="9.5" y="7" width="10" height="2.4" rx="1.2" fill={p.page} />
      <rect x="9.5" y="12" width="7" height="2" rx="1" fill={p.page} opacity="0.85" />
    </svg>
  );
}
