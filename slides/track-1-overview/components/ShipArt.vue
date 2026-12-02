<!-- The course's boat carrying your pack across rolling waves. -->
<template>
  <svg viewBox="-50 -50 220 170" aria-hidden="true">
    <defs>
      <clipPath id="ship-art-frame"><rect x="-50" y="-50" width="220" height="170" /></clipPath>
    </defs>
    <g clip-path="url(#ship-art-frame)">
      <g class="bob">
        <path d="M0 58 h112 l-20 26 h-72 z" fill="#a8461f" />
        <rect x="54" y="-34" width="5" height="92" fill="#1d2a33" />
        <path d="M61 -28 l40 70 h-40 z" fill="#ffffff" stroke="#e6d4b0" stroke-width="2" stroke-linejoin="round" />
        <path d="M52 -18 l-34 60 h34 z" fill="#f6c453" stroke="#e6d4b0" stroke-width="2" stroke-linejoin="round" />
        <rect x="14" y="40" width="34" height="18" rx="2" fill="#e6d4b0" stroke="#8a5a2b" stroke-width="2" />
        <path d="M31 43 l2 4 l4.4 0.4 l-3.3 2.9 l1 4.3 l-4.1 -2.4 l-4.1 2.4 l1 -4.3 l-3.3 -2.9 l4.4 -0.4 z" fill="#f6c453" />
        <path d="M59 -34 l20 7 l-20 7 z" fill="#0b5c8a" />
      </g>
      <path class="waves"
            d="M-120 86 q15 -9 30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 V 130 H -120 Z"
            fill="#0b5c8a" />
      <path class="waves slow"
            d="M-120 100 q15 -7 30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 V 130 H -120 Z"
            fill="#08425f" />
    </g>
  </svg>
</template>

<style scoped>
svg { display: block; width: 100%; height: auto; }
.bob { transform-box: fill-box; transform-origin: 50% 100%; animation: bob 2.8s ease-in-out infinite; }
@keyframes bob {
  0%, 100% { transform: translateY(0) rotate(-3deg); }
  50% { transform: translateY(6px) rotate(3deg); }
}
.waves { animation: roll 3s linear infinite; }
.waves.slow { animation-duration: 5s; animation-direction: reverse; }
@keyframes roll { from { transform: translateX(0); } to { transform: translateX(60px); } }
@media (prefers-reduced-motion: reduce) { .bob, .waves { animation: none; } }
</style>
