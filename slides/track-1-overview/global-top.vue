<!--
  Voyage progress bar: a boat sails from the anchor to the star as the talk goes on.
  Drawn above the slides (global-top). Hidden on the first and last slides, which have their own animated sea.
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useNav } from '@slidev/client'

const { currentPage, total } = useNav()
const progress = computed(() => (total.value > 1 ? (currentPage.value - 1) / (total.value - 1) : 0))
const visible = computed(() => currentPage.value > 1 && currentPage.value < total.value)
</script>

<template>
  <div v-if="visible" class="voyage-bar" aria-hidden="true">
    <svg class="end start-mark" viewBox="-30 -36 60 72">
      <g fill="none" stroke="#08425f" stroke-width="6" stroke-linecap="round">
        <circle cx="0" cy="-26" r="7" />
        <path d="M0 -19 V 26" />
        <path d="M-14 -6 H 14" />
        <path d="M-24 8 C -22 26, -9 30, 0 30 C 9 30, 22 26, 24 8" />
      </g>
    </svg>
    <div class="track">
      <div class="route" />
      <div class="boat-slot" :style="{ left: `calc(${progress} * (100% - 34px))` }">
        <BoatIcon class="boat" />
      </div>
    </div>
    <svg class="end finish-mark" viewBox="-40 -46 80 76">
      <path d="M0 -44 L 10 -18 L 38 -17 L 16 0 L 24 27 L 0 11 L -24 27 L -16 0 L -38 -17 L -10 -18 Z"
            fill="#f6c453" stroke="#d99a1e" stroke-width="3" stroke-linejoin="round" />
    </svg>
  </div>
</template>

<style scoped>
.voyage-bar {
  position: absolute;
  left: 3.5rem;
  right: 3.5rem;
  bottom: 0.55rem;
  height: 30px;
  display: flex;
  align-items: flex-end;
  gap: 0.5rem;
  pointer-events: none;
}
.end { width: 18px; height: 20px; flex: none; }
.track { position: relative; flex: 1; height: 100%; }
.route {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 7px;
  border-top: 3px dotted #a8461f;
  opacity: 0.55;
}
.boat-slot {
  position: absolute;
  bottom: 2px;
  width: 34px;
  transition: left 1.1s cubic-bezier(0.45, 0, 0.25, 1);
}
.boat {
  width: 34px;
  height: 30px;
  display: block;
  transform-origin: 50% 90%;
  animation: bar-bob 2.6s ease-in-out infinite;
}
@keyframes bar-bob {
  0%, 100% { transform: translateY(0) rotate(-4deg); }
  50% { transform: translateY(-3px) rotate(4deg); }
}
</style>
