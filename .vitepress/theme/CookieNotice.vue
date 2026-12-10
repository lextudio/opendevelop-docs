<script setup lang="ts">
import { onMounted } from 'vue'
import { asking, choose, start } from './consent'

onMounted(start)
</script>

<template>
  <section v-if="asking" class="cookie-notice" aria-label="Cookies">
    <p>
      May this site use Google Analytics? It sets cookies and tells us which pages are read. The site works the same
      without it. <a href="/privacy">Privacy</a>
    </p>
    <div class="buttons">
      <button type="button" @click="choose('rejected')">Reject</button>
      <button type="button" @click="choose('accepted')">Accept</button>
    </div>
  </section>
</template>

<style scoped>
.cookie-notice {
  position: fixed;
  z-index: 50;
  right: 16px;
  bottom: 16px;
  max-width: 400px;
  margin-left: 16px;
  padding: 16px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 8px;
  background: var(--vp-c-bg-elv);
  box-shadow: var(--vp-shadow-3);
  font-size: 14px;
  line-height: 22px;
}
a { color: var(--vp-c-brand-1); text-decoration: underline; }
.buttons { display: flex; gap: 8px; margin-top: 12px; }
button {
  flex: 1;
  padding: 6px 16px;
  border: 1px solid var(--vp-c-brand-1);
  border-radius: 6px;
  color: var(--vp-c-brand-1);
  font-weight: 500;
}
button:hover { background: var(--vp-c-brand-soft); }
</style>
