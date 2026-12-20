<script setup lang="ts">
import { onMounted } from 'vue'
import { asking, choose, start } from './consent'
import { useTexts } from './texts'

const texts = useTexts()
onMounted(start)
</script>

<template>
  <section v-if="asking" class="cookie-notice" aria-label="Cookies">
    <p>
      {{ texts.question }} <a :href="texts.privacyLink">{{ texts.privacy }}</a>
    </p>
    <div class="buttons">
      <button type="button" @click="choose('rejected')">{{ texts.reject }}</button>
      <button type="button" @click="choose('accepted')">{{ texts.accept }}</button>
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
