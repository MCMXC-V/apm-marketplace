<!--
  Animated sea for the cover and closing slides: rolling waves, drifting clouds,
  and the course's boat bobbing along with a pack on board.
-->
<script setup lang="ts">
function wave(y: number, amp: number, half: number, width: number) {
  let d = `M0 ${y} Q ${half / 2} ${y - amp} ${half} ${y}`
  for (let x = half * 2; x <= width; x += half) d += ` T ${x} ${y}`
  return `${d} V 300 H 0 Z`
}
// boatX: where the boat sails, in the scene's 1200-wide coordinates.
withDefaults(defineProps<{ boatX?: number }>(), { boatX: 800 })

const far = wave(150, 10, 120, 1500)
const near = wave(196, 14, 120, 1500)
</script>

<template>
  <svg class="sea-scene" viewBox="0 0 1200 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
    <!-- Sun -->
    <g class="sun">
      <circle cx="1060" cy="60" r="56" fill="#f6c453" opacity="0.25" />
      <circle cx="1060" cy="60" r="38" fill="#f6c453" />
    </g>

    <!-- Clouds -->
    <g class="cloud cloud-a" fill="#ffffff" opacity="0.9">
      <ellipse cx="620" cy="70" rx="46" ry="15" /><ellipse cx="648" cy="58" rx="28" ry="17" />
    </g>
    <g class="cloud cloud-b" fill="#ffffff" opacity="0.8">
      <ellipse cx="900" cy="34" rx="38" ry="12" /><ellipse cx="922" cy="25" rx="22" ry="13" />
    </g>

    <!-- Far waves -->
    <path class="wave wave-far" :d="far" fill="#0b5c8a" />

    <!-- Boat with a pack on board -->
    <g :transform="`translate(${boatX} 74)`">
      <g class="sway">
        <g class="bob">
          <path d="M0 58 h112 l-20 26 h-72 z" fill="#a8461f" />
          <rect x="54" y="-34" width="5" height="92" fill="#1d2a33" />
          <path d="M61 -28 l40 70 h-40 z" fill="#ffffff" stroke="#e6d4b0" stroke-width="2" stroke-linejoin="round" />
          <path d="M52 -18 l-34 60 h34 z" fill="#f6c453" stroke="#e6d4b0" stroke-width="2" stroke-linejoin="round" />
          <rect x="14" y="40" width="34" height="18" rx="2" fill="#e6d4b0" stroke="#8a5a2b" stroke-width="2" />
          <path d="M59 -34 l20 7 l-20 7 z" fill="#0b5c8a" class="pennant" />
        </g>
      </g>
    </g>

    <!-- Near waves -->
    <path class="wave wave-near" :d="near" fill="#08425f" />
    <g class="crests" fill="none" stroke="#ffffff" stroke-opacity="0.35" stroke-width="3" stroke-linecap="round">
      <path d="M90 240 q14 -8 28 0 t28 0" /><path d="M330 268 q14 -8 28 0 t28 0" />
      <path d="M620 250 q14 -8 28 0 t28 0" /><path d="M880 276 q14 -8 28 0 t28 0" />
      <path d="M1080 244 q14 -8 28 0 t28 0" /><path d="M1320 262 q14 -8 28 0 t28 0" />
    </g>
  </svg>
</template>

<style scoped>
.sea-scene { display: block; width: 100%; }

.wave-far { animation: roll 14s linear infinite; }
.wave-near { animation: roll 8s linear infinite; }
.crests { animation: roll 8s linear infinite; }
@keyframes roll {
  from { transform: translateX(0); }
  to { transform: translateX(-240px); }
}

.sway { animation: sway 9s ease-in-out infinite alternate; }
@keyframes sway {
  from { transform: translateX(-60px); }
  to { transform: translateX(60px); }
}

.bob {
  transform-box: fill-box;
  transform-origin: 50% 100%;
  animation: bob 3s ease-in-out infinite;
}
@keyframes bob {
  0%, 100% { transform: translateY(0) rotate(-3deg); }
  50% { transform: translateY(8px) rotate(3deg); }
}

.pennant {
  transform-box: fill-box;
  transform-origin: 0% 50%;
  animation: flutter 0.9s ease-in-out infinite alternate;
}
@keyframes flutter {
  from { transform: scaleX(1); }
  to { transform: scaleX(0.75) skewY(4deg); }
}

.cloud-a { animation: drift 40s linear infinite; }
.cloud-b { animation: drift 55s linear infinite reverse; }
@keyframes drift {
  0%, 100% { transform: translateX(0); }
  50% { transform: translateX(120px); }
}

.sun { transform-box: fill-box; transform-origin: center; animation: glow 4s ease-in-out infinite; }
@keyframes glow {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.06); }
}

@media (prefers-reduced-motion: reduce) {
  .wave-far, .wave-near, .crests, .sway, .bob, .pennant, .cloud-a, .cloud-b, .sun { animation: none; }
}
</style>
