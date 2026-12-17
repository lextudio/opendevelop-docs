<script setup lang="ts">
import { asking } from './consent'
import { useTexts } from './texts'

const texts = useTexts()
</script>

<template>
  <button type="button" class="cookie-settings" @click="asking = true">{{ texts.settings }}</button>
</template>

<style scoped>
.cookie-settings { color: var(--vp-c-brand-1); font-weight: 500; text-decoration: underline; }
</style>
