<script setup>
import { onMounted, ref } from 'vue'

import { api } from '../api'

const levels = ['iniciante', 'junior', 'pleno', 'senior']
const profile = ref(null)
const challenges = ref([])
const level = ref('')
const repoUrls = ref({})
const notes = ref({})
const error = ref('')
const success = ref('')

async function loadChallenges() {
  error.value = ''
  try {
    const query = level.value ? `?level=${level.value}` : ''
    challenges.value = await api.get(`/challenges${query}`)
  } catch (err) {
    error.value = err.message
  }
}

async function submit(challengeId) {
  error.value = ''
  success.value = ''
  try {
    await api.post(`/challenges/${challengeId}/submissions`, {
      repo_url: repoUrls.value[challengeId] || '',
      notes: notes.value[challengeId] || '',
    })
    success.value = 'Submissão enviada! Um tutor vai avaliar seu repositório.'
    repoUrls.value[challengeId] = ''
    notes.value[challengeId] = ''
  } catch (err) {
    error.value = err.message
  }
}

onMounted(async () => {
  try {
    profile.value = await api.get('/candidates/me')
    level.value = profile.value.level
    await loadChallenges()
  } catch (err) {
    error.value = err.message
  }
})
</script>

<template>
  <section>
    <h1>Desafios por nível</h1>
    <p class="muted">
      Seu nível atual: <strong>{{ profile?.level || '—' }}</strong>. Submissões em
      nível superior ficam bloqueadas até a progressão.
    </p>
    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <p v-if="success" class="success" role="status">{{ success }}</p>

    <div class="card">
      <label for="level-filter">Filtrar por nível</label>
      <select id="level-filter" v-model="level" @change="loadChallenges">
        <option value="">Todos</option>
        <option v-for="item in levels" :key="item" :value="item">{{ item }}</option>
      </select>
    </div>

    <p v-if="challenges.length === 0">Nenhum desafio ativo para este filtro.</p>
    <article v-for="challenge in challenges" :key="challenge.id" class="card">
      <div class="section-title">
        <h2>{{ challenge.title }}</h2>
        <span class="badge">{{ challenge.level }}</span>
      </div>
      <p>{{ challenge.description }}</p>
      <p><strong>Critérios:</strong> {{ challenge.criteria }}</p>
      <p class="muted">Prazo sugerido: {{ challenge.suggested_days }} dias</p>
      <form @submit.prevent="submit(challenge.id)">
        <label :for="`repo-${challenge.id}`">URL do repositório</label>
        <input
          :id="`repo-${challenge.id}`"
          v-model="repoUrls[challenge.id]"
          type="url"
          required
          placeholder="https://github.com/usuario/repositorio"
        />
        <label :for="`notes-${challenge.id}`">Observações (opcional)</label>
        <textarea :id="`notes-${challenge.id}`" v-model="notes[challenge.id]"></textarea>
        <button class="button" type="submit">Submeter desafio</button>
      </form>
    </article>
  </section>
</template>