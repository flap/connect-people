<script setup>
import { onMounted, ref } from 'vue'

import { api } from '../api'

const levels = ['iniciante', 'junior', 'pleno', 'senior']
const profile = ref(null)
const jobs = ref([])
const candidates = ref([])
const applications = ref({})
const error = ref('')
const success = ref('')
const filters = ref({ level: '', skill: '', available: '' })
const newJob = ref({
  title: '',
  description: '',
  desired_level: 'junior',
  work_model: 'remoto',
  location: '',
})

async function load() {
  error.value = ''
  try {
    profile.value = await api.get('/companies/me')
    if (profile.value.is_complete) {
      jobs.value = await api.get('/companies/me/jobs')
    }
  } catch (err) {
    error.value = err.message
  }
}

async function saveProfile() {
  error.value = ''
  success.value = ''
  try {
    profile.value = await api.put('/companies/me', {
      name: profile.value.name,
      segment: profile.value.segment,
      website: profile.value.website,
      description: profile.value.description,
    })
    success.value = 'Cadastro da empresa atualizado.'
    await load()
  } catch (err) {
    error.value = err.message
  }
}

async function createJob() {
  error.value = ''
  success.value = ''
  try {
    await api.post('/jobs', newJob.value)
    success.value = 'Vaga publicada.'
    newJob.value = {
      title: '',
      description: '',
      desired_level: 'junior',
      work_model: 'remoto',
      location: '',
    }
    await load()
  } catch (err) {
    error.value = err.message
  }
}

async function closeJob(jobId) {
  error.value = ''
  try {
    await api.patch(`/jobs/${jobId}`, { status: 'closed' })
    await load()
  } catch (err) {
    error.value = err.message
  }
}

async function searchCandidates() {
  error.value = ''
  try {
    const params = new URLSearchParams()
    if (filters.value.level) params.set('level', filters.value.level)
    if (filters.value.skill) params.set('skill', filters.value.skill)
    if (filters.value.available !== '') params.set('available', filters.value.available)
    const query = params.toString() ? `?${params.toString()}` : ''
    candidates.value = await api.get(`/candidates/search${query}`)
  } catch (err) {
    error.value = err.message
  }
}

async function loadApplications(jobId) {
  error.value = ''
  try {
    applications.value[jobId] = await api.get(`/jobs/${jobId}/applications`)
  } catch (err) {
    error.value = err.message
  }
}

onMounted(load)
</script>

<template>
  <section v-if="profile">
    <h1>Painel da empresa</h1>
    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <p v-if="success" class="success" role="status">{{ success }}</p>

    <article class="card">
      <h2>Cadastro da empresa</h2>
      <form @submit.prevent="saveProfile">
        <label for="company-name">Nome</label>
        <input id="company-name" v-model="profile.name" maxlength="160" />
        <label for="company-segment">Segmento</label>
        <input id="company-segment" v-model="profile.segment" maxlength="120" />
        <label for="company-website">Site</label>
        <input
          id="company-website"
          v-model="profile.website"
          type="url"
          placeholder="https://empresa.com"
        />
        <label for="company-description">Descrição</label>
        <textarea
          id="company-description"
          v-model="profile.description"
          maxlength="2000"
        ></textarea>
        <button class="button" type="submit">Salvar cadastro</button>
      </form>
      <p v-if="!profile.is_complete" class="muted">
        Preencha nome, segmento e descrição para buscar candidatos e publicar vagas.
      </p>
    </article>

    <template v-if="profile.is_complete">
      <article class="card">
        <h2>Buscar profissionais</h2>
        <form class="grid grid-3" @submit.prevent="searchCandidates">
          <div>
            <label for="filter-level">Nível</label>
            <select id="filter-level" v-model="filters.level">
              <option value="">Todos</option>
              <option v-for="level in levels" :key="level" :value="level">{{ level }}</option>
            </select>
          </div>
          <div>
            <label for="filter-skill">Skill</label>
            <input id="filter-skill" v-model="filters.skill" placeholder="python" />
          </div>
          <div>
            <label for="filter-available">Disponibilidade</label>
            <select id="filter-available" v-model="filters.available">
              <option value="">Todos</option>
              <option value="true">Disponíveis</option>
              <option value="false">Indisponíveis</option>
            </select>
          </div>
          <div>
            <button class="button" type="submit">Buscar</button>
          </div>
        </form>
        <ul class="list-reset">
          <li v-for="candidate in candidates" :key="candidate.id">
            <div class="section-title">
              <div>
                <strong>{{ candidate.name }}</strong>
                <span class="badge">{{ candidate.level }}</span>
                <span v-if="candidate.available" class="badge badge-open">disponível</span>
              </div>
              <RouterLink class="button button-secondary button-small" :to="`/perfil/${candidate.id}`">
                Ver perfil
              </RouterLink>
            </div>
            <p class="muted">{{ candidate.city }} · {{ candidate.skills.join(', ') }}</p>
          </li>
        </ul>
      </article>

      <article class="card">
        <h2>Publicar vaga</h2>
        <form @submit.prevent="createJob">
          <label for="job-title">Título</label>
          <input id="job-title" v-model="newJob.title" minlength="3" required />
          <label for="job-description">Descrição</label>
          <textarea
            id="job-description"
            v-model="newJob.description"
            minlength="10"
            required
          ></textarea>
          <div class="grid grid-3">
            <div>
              <label for="job-level">Nível desejado</label>
              <select id="job-level" v-model="newJob.desired_level">
                <option v-for="level in levels" :key="level" :value="level">{{ level }}</option>
              </select>
            </div>
            <div>
              <label for="job-model">Modelo</label>
              <select id="job-model" v-model="newJob.work_model">
                <option value="remoto">Remoto</option>
                <option value="hibrido">Híbrido</option>
                <option value="presencial">Presencial</option>
              </select>
            </div>
            <div>
              <label for="job-location">Localização</label>
              <input id="job-location" v-model="newJob.location" />
            </div>
          </div>
          <button class="button" type="submit">Publicar vaga</button>
        </form>
      </article>

      <article class="card">
        <h2>Minhas vagas</h2>
        <p v-if="jobs.length === 0" class="muted">Nenhuma vaga publicada.</p>
        <ul class="list-reset">
          <li v-for="job in jobs" :key="job.id">
            <div class="section-title">
              <div>
                <strong>{{ job.title }}</strong>
                <span class="badge" :class="`badge-${job.status}`">{{ job.status }}</span>
                <span class="badge">{{ job.desired_level }}</span>
              </div>
              <div class="actions">
                <button
                  class="button button-secondary button-small"
                  type="button"
                  @click="loadApplications(job.id)"
                >
                  Ver candidaturas
                </button>
                <button
                  v-if="job.status === 'open'"
                  class="button button-secondary button-small"
                  type="button"
                  @click="closeJob(job.id)"
                >
                  Encerrar
                </button>
              </div>
            </div>
            <ul v-if="applications[job.id]" class="list-reset">
              <li v-for="application in applications[job.id]" :key="application.id">
                <strong>{{ application.candidate_name }}</strong> —
                <RouterLink :to="`/perfil/${application.candidate_id}`">ver perfil</RouterLink>
                <p v-if="application.message" class="muted">{{ application.message }}</p>
              </li>
              <li v-if="applications[job.id].length === 0" class="muted">
                Nenhuma candidatura ainda.
              </li>
            </ul>
          </li>
        </ul>
      </article>
    </template>
  </section>
  <p v-else-if="error" class="error" role="alert">{{ error }}</p>
  <p v-else>Carregando painel…</p>
</template>