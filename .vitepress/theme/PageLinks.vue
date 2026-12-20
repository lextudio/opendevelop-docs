<script setup lang="ts">
import CookieSettings from './CookieSettings.vue'
import { useTexts } from './texts'

const texts = useTexts()
</script>

<!-- The footer of the default theme is hidden on pages with a sidebar. -->
<template>
  <p class="page-links"><a :href="texts.privacyLink">{{ texts.privacy }}</a> · <CookieSettings /></p>
</template>

<style scoped>
.page-links { margin-top: 32px; font-size: 14px; color: var(--vp-c-text-2); }
a { color: var(--vp-c-brand-1); font-weight: 500; text-decoration: underline; }
</style>
