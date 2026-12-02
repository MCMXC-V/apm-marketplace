<!-- The marketplace island from the course banner, with your pack crate waiting to ship. -->
<template>
  <svg viewBox="-50 -10 280 170" aria-hidden="true">
    <ellipse cx="85" cy="128" rx="128" ry="28" fill="#e6d4b0" />
    <ellipse cx="85" cy="122" rx="112" ry="21" fill="#f7eedc" />
    <g>
      <rect x="10" y="40" width="8" height="66" fill="#8a5a2b" />
      <rect x="152" y="40" width="8" height="66" fill="#8a5a2b" />
      <rect x="0" y="70" width="170" height="38" rx="4" fill="#c98b52" />
      <path d="M-6 42 h182 l-14 -34 h-154 z" fill="#ffffff" />
      <path d="M8 8 h22 l-8 34 h-28 z M52 8 h22 l-2 34 h-28 z M96 8 h22 l4 34 h-28 z M140 8 h22 l10 34 h-28 z" fill="#a8461f" />
      <rect x="22" y="56" width="30" height="24" rx="3" fill="#e6d4b0" stroke="#8a5a2b" stroke-width="2" />
      <rect x="62" y="52" width="30" height="28" rx="3" fill="#d8ecf6" stroke="#0b5c8a" stroke-width="2" />
      <rect x="102" y="56" width="30" height="24" rx="3" fill="#f6c453" stroke="#8a5a2b" stroke-width="2" />
    </g>
    <!-- Your pack -->
    <g class="crate" transform="translate(178 92)">
      <g class="hop">
        <rect x="0" y="0" width="38" height="28" rx="3" fill="#e6d4b0" stroke="#8a5a2b" stroke-width="2.5" />
        <path d="M0 9 h38" stroke="#8a5a2b" stroke-width="2" />
        <path d="M19 12 l3 6 l6 0.5 l-4.5 4 l1.5 6 l-6 -3.5 l-6 3.5 l1.5 -6 l-4.5 -4 l6 -0.5 z" fill="#f6c453" stroke="#d99a1e" stroke-width="1" />
      </g>
    </g>
  </svg>
</template>

<style scoped>
svg { display: block; width: 100%; height: auto; }
.hop { transform-box: fill-box; transform-origin: 50% 100%; animation: hop 2.4s ease-in-out infinite; }
@keyframes hop {
  0%, 70%, 100% { transform: translateY(0); }
  80% { transform: translateY(-7px) rotate(-4deg); }
  90% { transform: translateY(0) rotate(2deg); }
}
@media (prefers-reduced-motion: reduce) { .hop { animation: none; } }
</style>
