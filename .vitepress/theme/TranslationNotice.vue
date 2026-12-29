<script setup lang="ts">
import { computed } from 'vue'
import { useData } from 'vitepress'
import { languages } from '../languages'
import { useTexts } from './texts'

const { page } = useData()
const texts = useTexts()
const folder = computed(() => page.value.relativePath.split('/')[0])
// The path of the same page in English. Every translated page has one.
const original = computed(() => '/' + page.value.relativePath.slice(folder.value.length + 1).replace(/(^|\/)index\.md$/, '$1').replace(/\.md$/, ''))
const feedback = computed(() => `https://github.com/lextudio/OpenDevelop/issues/${languages[folder.value]?.feedback}`)
</script>

<!-- Says that a page is a translation that nobody has checked. -->
<template>
  <p v-if="texts.notice && !page.isNotFound" class="translation-notice">
    {{ texts.notice.text }}
    <a :href="original" hreflang="en">{{ texts.notice.english }}</a> · <a :href="feedback">{{ texts.notice.report }}</a>
  </p>
</template>

<style scoped>
.translation-notice { margin: 0 auto 24px; max-width: 1152px; padding: 10px 16px; border-radius: 8px; font-size: 14px; line-height: 22px; background-color: var(--vp-c-default-soft); color: var(--vp-c-text-2); }
a { color: var(--vp-c-brand-1); font-weight: 500; text-decoration: underline; }
</style>
