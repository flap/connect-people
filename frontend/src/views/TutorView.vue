<script setup>
import { onMounted, ref } from 'vue'

import { api } from '../api'

const levels = ['iniciante', 'junior', 'pleno', 'senior']
const profile = ref(null)
const challenges = ref([])
const pending = ref([])
const verdicts = ref({})
const feedbacks = ref({})
const error = ref('')
const success = ref('')
const newChallenge = ref({
  title: '',
  description: '',
  level: 'iniciante',
  criteria: '',
  suggested_days: 7,
})

async function load() {
  error.value = ''
  try {
    profile.value = await api.get('/tutors/me')
    if (profile.value.is_complete) {
      const [myChallenges, pendingSubmissions] = await Promise.all([
        api.get('/tutors/me/challenges'),
        api.get('/submissions/pending'),
      ])
      challenges.value = myChallenges
      pending.value = pendingSubmissions
    }
  } catch (err) {
    error.value = err.message
  }
}

async function saveProfile() {
  error.value = ''
  success.value = ''
  try {
    profile.value = await api.put('/tutors/me', {
      name: profile.value.name,
      area: profile.value.area,
      bio: profile.value.bio,
    })
    success.value = 'Cadastro de tutor atualizado.'
    await load()
  } catch (err) {
    error.value = err.message
  }
}

async function createChallenge() {
  error.value = ''
  success.value = ''
  try {
    await api.post('/challenges', newChallenge.value)
    success.value = 'Desafio cadastrado.'
    newChallenge.value = {
      title: '',
      description: '',
      level: 'iniciante',
      criteria: '',
      suggested_days: 7,
    }
    await load()
  } catch (err) {
    error.value = err.message
  }
}

async function toggleChallenge(challenge) {
  error.value = ''
  try {
    await api.patch(`/challenges/${challenge.id}`, { active: !challenge.active })
    await load()
  } catch (err) {
    error.value = err.message
  }
}

async function evaluate(submissionId) {
  error.value = ''
  success.value = ''
  try {
    await api.post(`/submissions/${submissionId}/evaluation`, {
      verdict: verdicts.value[submissionId] || 'approved',
      feedback: feedbacks.value[submissionId] || '',
    })
    success.value = 'Avaliação registrada com feedback.'
    await load()
  } catch (err) {
    error.value = err.message
  }
}

onMounted(load)
</script>

<template>
  <section v-if="profile">
    <h1>Painel do tutor</h1>
    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <p v-if="success" class="success" role="status">{{ success }}</p>

    <article class="card">
      <h2>Meu cadastro</h2>
      <form @submit.prevent="saveProfile">
        <label for="tutor-name">Nome</label>
        <input id="tutor-name" v-model="profile.name" maxlength="120" />
        <label for="tutor-area">Área de atuação</label>
        <input id="tutor-area" v-model="profile.area" maxlength="120" />
        <label for="tutor-bio">Bio</label>
        <textarea id="tutor-bio" v-model="profile.bio" maxlength="2000"></textarea>
        <button class="button" type="submit">Salvar cadastro</button>
      </form>
      <p v-if="!profile.is_complete" class="muted">
        Preencha nome, área e bio para cadastrar desafios e avaliar submissões.
      </p>
    </article>

    <template v-if="profile.is_complete">
      <article class="card">
        <h2>Novo desafio</h2>
        <form @submit.prevent="createChallenge">
          <label for="challenge-title">Título</label>
          <input id="challenge-title" v-model="newChallenge.title" minlength="3" required />
          <label for="challenge-description">Descrição</label>
          <textarea
            id="challenge-description"
            v-model="newChallenge.description"
            minlength="10"
            required
          ></textarea>
          <label for="challenge-level">Nível</label>
          <select id="challenge-level" v-model="newChallenge.level">
            <option v-for="level in levels" :key="level" :value="level">{{ level }}</option>
          </select>
          <label for="challenge-criteria">Critérios de avaliação</label>
          <textarea
            id="challenge-criteria"
            v-model="newChallenge.criteria"
            minlength="10"
            required
          ></textarea>
          <label for="challenge-days">Prazo sugerido (dias)</label>
          <input
            id="challenge-days"
            v-model.number="newChallenge.suggested_days"
            type="number"
            min="1"
            max="90"
          />
          <button class="button" type="submit">Cadastrar desafio</button>
        </form>
      </article>

      <article class="card">
        <h2>Meus desafios</h2>
        <p v-if="challenges.length === 0" class="muted">Nenhum desafio cadastrado.</p>
        <ul class="list-reset">
          <li v-for="challenge in challenges" :key="challenge.id">
            <div class="section-title">
              <strong>{{ challenge.title }}</strong>
              <div class="actions">
                <span class="badge">{{ challenge.level }}</span>
                <button
                  class="button button-secondary button-small"
                  type="button"
                  @click="toggleChallenge(challenge)"
                >
                  {{ challenge.active ? 'Desativar' : 'Ativar' }}
                </button>
              </div>
            </div>
          </li>
        </ul>
      </article>

      <article class="card">
        <h2>Submissões pendentes</h2>
        <p v-if="pending.length === 0" class="muted">Nada para avaliar no momento.</p>
        <ul class="list-reset">
          <li v-for="submission in pending" :key="submission.id">
            <p>
              <strong>{{ submission.candidate_name }}</strong> ·
              {{ submission.challenge_title }} ({{ submission.challenge_level }}) ·
              tentativa {{ submission.attempt }}
            </p>
            <p>
              <a :href="submission.repo_url" target="_blank" rel="noopener noreferrer">
                {{ submission.repo_url }}
              </a>
            </p>
            <p v-if="submission.notes" class="muted">{{ submission.notes }}</p>
            <form @submit.prevent="evaluate(submission.id)">
              <label :for="`verdict-${submission.id}`">Parecer</label>
              <select :id="`verdict-${submission.id}`" v-model="verdicts[submission.id]">
                <option value="approved">Aprovado</option>
                <option value="rejected">Reprovado</option>
              </select>
              <label :for="`feedback-${submission.id}`">Feedback (obrigatório)</label>
              <textarea
                :id="`feedback-${submission.id}`"
                v-model="feedbacks[submission.id]"
                minlength="10"
                required
              ></textarea>
              <button class="button button-small" type="submit">Registrar avaliação</button>
            </form>
          </li>
        </ul>
      </article>
    </template>
  </section>
  <p v-else-if="error" class="error" role="alert">{{ error }}</p>
  <p v-else>Carregando painel…</p>
</template>