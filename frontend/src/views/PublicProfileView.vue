<script setup>
import { onMounted, ref } from 'vue'

import { api } from '../api'

const props = defineProps({
  id: { type: String, required: true },
})

const profile = ref(null)
const error = ref('')

onMounted(async () => {
  try {
    profile.value = await api.get(`/candidates/${props.id}/public`)
  } catch (err) {
    error.value = err.message
  }
})
</script>

<template>
  <section v-if="profile">
    <article class="card">
      <div class="section-title">
        <div>
          <h1>{{ profile.name }}</h1>
          <p class="muted">
            {{ profile.city || 'Localização não informada' }} ·
            <span v-if="profile.available">disponível para oportunidades</span>
            <span v-else>indisponível no momento</span>
          </p>
        </div>
        <span class="badge">Nível: {{ profile.level }}</span>
      </div>
      <p v-if="profile.summary">{{ profile.summary }}</p>
      <p v-if="profile.skills.length">
        <span v-for="skill in profile.skills" :key="skill" class="chip">{{ skill }}</span>
      </p>
      <p v-if="profile.linkedin_url">
        <a :href="profile.linkedin_url" target="_blank" rel="noopener noreferrer">
          Perfil no LinkedIn
        </a>
      </p>
    </article>

    <article class="card">
      <h2>Histórico de desafios</h2>
      <p v-if="profile.history.length === 0" class="muted">
        Nenhum desafio avaliado ainda.
      </p>
      <ul class="list-reset">
        <li v-for="(item, index) in profile.history" :key="index">
          <div class="section-title">
            <strong>{{ item.challenge_title }}</strong>
            <span class="badge" :class="`badge-${item.status}`">{{ item.status }}</span>
          </div>
          <p class="muted">Nível {{ item.challenge_level }}</p>
          <p v-if="item.feedback"><strong>Feedback do tutor:</strong> {{ item.feedback }}</p>
        </li>
      </ul>
    </article>
  </section>
  <p v-else-if="error" class="error" role="alert">{{ error }}</p>
  <p v-else>Carregando perfil…</p>
</template>