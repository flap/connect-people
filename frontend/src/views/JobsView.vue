<script setup>
import { onMounted, ref } from 'vue'

import { api } from '../api'
import { session } from '../store'

const jobs = ref([])
const error = ref('')
const success = ref('')
const loading = ref(true)
const applyingTo = ref(null)
const message = ref('')

async function load() {
  loading.value = true
  error.value = ''
  try {
    jobs.value = await api.get('/jobs')
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}

async function apply(jobId) {
  error.value = ''
  success.value = ''
  try {
    await api.post(`/jobs/${jobId}/applications`, { message: message.value })
    success.value = 'Candidatura enviada! Acompanhe no seu painel.'
    applyingTo.value = null
    message.value = ''
  } catch (err) {
    error.value = err.message
  }
}

onMounted(load)
</script>

<template>
  <section>
    <h1>Vagas abertas</h1>
    <p class="muted">Oportunidades publicadas por empresas da comunidade.</p>
    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <p v-if="success" class="success" role="status">{{ success }}</p>
    <p v-if="loading">Carregando vagas…</p>
    <p v-else-if="jobs.length === 0">Nenhuma vaga aberta no momento.</p>

    <article v-for="job in jobs" :key="job.id" class="card">
      <div class="section-title">
        <div>
          <h2>{{ job.title }}</h2>
          <p class="muted">
            {{ job.company_name }} · {{ job.work_model }} · {{ job.location || 'Remoto' }}
          </p>
        </div>
        <span class="badge">{{ job.desired_level }}</span>
      </div>
      <p>{{ job.description }}</p>
      <div v-if="session.user?.role === 'candidato'">
        <button
          v-if="applyingTo !== job.id"
          class="button button-small"
          type="button"
          @click="applyingTo = job.id"
        >
          Candidatar-se
        </button>
        <form v-else @submit.prevent="apply(job.id)">
          <label :for="`message-${job.id}`">Mensagem para a empresa (opcional)</label>
          <textarea :id="`message-${job.id}`" v-model="message"></textarea>
          <div class="actions">
            <button class="button button-small" type="submit">Enviar candidatura</button>
            <button
              class="button button-secondary button-small"
              type="button"
              @click="applyingTo = null"
            >
              Cancelar
            </button>
          </div>
        </form>
      </div>
      <p v-else class="muted">
        <RouterLink to="/login">Entre como candidato</RouterLink> para se candidatar.
      </p>
    </article>
  </section>
</template>