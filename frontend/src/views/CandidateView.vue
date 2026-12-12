<script setup>
import { onMounted, ref } from 'vue'

import { api } from '../api'

const profile = ref(null)
const submissions = ref([])
const notifications = ref([])
const error = ref('')
const success = ref('')
const saving = ref(false)

async function load() {
  error.value = ''
  try {
    const [me, mySubmissions, myNotifications] = await Promise.all([
      api.get('/candidates/me'),
      api.get('/candidates/me/submissions'),
      api.get('/notifications'),
    ])
    profile.value = me
    submissions.value = mySubmissions
    notifications.value = myNotifications
  } catch (err) {
    error.value = err.message
  }
}

async function saveProfile() {
  saving.value = true
  error.value = ''
  success.value = ''
  try {
    profile.value = await api.put('/candidates/me', {
      name: profile.value.name,
      summary: profile.value.summary,
      skills: profile.value.skills,
      linkedin_url: profile.value.linkedin_url,
      city: profile.value.city,
      public: profile.value.public,
      available: profile.value.available,
    })
    success.value = 'Perfil atualizado.'
  } catch (err) {
    error.value = err.message
  } finally {
    saving.value = false
  }
}

async function markRead() {
  await api.post('/notifications/read')
  notifications.value = notifications.value.map((item) => ({ ...item, read: true }))
}

onMounted(load)
</script>

<template>
  <section v-if="profile">
    <div class="section-title">
      <h1>Meu painel</h1>
      <span class="badge">Nível: {{ profile.level }}</span>
    </div>
    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <p v-if="success" class="success" role="status">{{ success }}</p>
    <p v-if="!profile.is_complete" class="muted">
      Complete seu perfil para submeter desafios e aparecer na busca das empresas.
    </p>

    <div class="grid grid-2">
      <article class="card">
        <h2>Perfil profissional</h2>
        <form @submit.prevent="saveProfile">
          <label for="name">Nome</label>
          <input id="name" v-model="profile.name" maxlength="120" />

          <label for="summary">Resumo profissional</label>
          <textarea id="summary" v-model="profile.summary" maxlength="2000"></textarea>

          <label for="skills">Skills (separadas por vírgula)</label>
          <input id="skills" v-model="profile.skills" maxlength="500" />

          <label for="linkedin">LinkedIn</label>
          <input
            id="linkedin"
            v-model="profile.linkedin_url"
            type="url"
            placeholder="https://www.linkedin.com/in/seu-perfil"
          />

          <label for="city">Cidade / disponibilidade remota</label>
          <input id="city" v-model="profile.city" maxlength="120" />

          <label class="checkbox">
            <input v-model="profile.public" type="checkbox" />
            Perfil público (aparece na busca das empresas)
          </label>
          <label class="checkbox">
            <input v-model="profile.available" type="checkbox" />
            Disponível para oportunidades
          </label>

          <button class="button" type="submit" :disabled="saving">
            {{ saving ? 'Salvando…' : 'Salvar perfil' }}
          </button>
        </form>
        <p>
          <RouterLink :to="`/perfil/${profile.id}`">Ver meu perfil público</RouterLink>
        </p>
      </article>

      <article class="card">
        <div class="section-title">
          <h2>Notificações</h2>
          <button class="button button-secondary button-small" type="button" @click="markRead">
            Marcar como lidas
          </button>
        </div>
        <p v-if="notifications.length === 0" class="muted">Nenhuma notificação.</p>
        <ul class="list-reset">
          <li v-for="item in notifications" :key="item.id" :class="{ unread: !item.read }">
            {{ item.message }}
          </li>
        </ul>
      </article>
    </div>

    <article class="card">
      <div class="section-title">
        <h2>Minhas submissões</h2>
        <RouterLink class="button button-small" to="/desafios">Ver desafios</RouterLink>
      </div>
      <p v-if="submissions.length === 0" class="muted">
        Você ainda não submeteu desafios.
      </p>
      <ul class="list-reset">
        <li v-for="submission in submissions" :key="submission.id">
          <div class="section-title">
            <strong>{{ submission.challenge_title }}</strong>
            <span class="badge" :class="`badge-${submission.status}`">
              {{ submission.status }}
            </span>
          </div>
          <p class="muted">
            Nível {{ submission.challenge_level }} · Tentativa {{ submission.attempt }} ·
            <a :href="submission.repo_url" target="_blank" rel="noopener noreferrer">
              repositório
            </a>
          </p>
          <p v-if="submission.evaluation">
            <strong>Feedback:</strong> {{ submission.evaluation.feedback }}
          </p>
        </li>
      </ul>
    </article>
  </section>
  <p v-else-if="error" class="error" role="alert">{{ error }}</p>
  <p v-else>Carregando painel…</p>
</template>

<style scoped>
.unread {
  color: var(--text);
}
</style>