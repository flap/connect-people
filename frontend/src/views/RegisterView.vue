<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

import { api } from '../api'
import { homeFor, saveSession } from '../store'

const router = useRouter()
const email = ref('')
const password = ref('')
const role = ref('candidato')
const error = ref('')
const loading = ref(false)

async function submit() {
  error.value = ''
  loading.value = true
  try {
    const data = await api.post('/auth/register', {
      email: email.value,
      password: password.value,
      role: role.value,
    })
    saveSession(data.access_token, data.user)
    router.push(homeFor(data.user.role))
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <section class="card form-card">
    <h1>Criar conta</h1>
    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <form @submit.prevent="submit">
      <label for="email">E-mail</label>
      <input id="email" v-model="email" type="email" required autocomplete="email" />

      <label for="password">Senha (mínimo 8 caracteres)</label>
      <input
        id="password"
        v-model="password"
        type="password"
        minlength="8"
        required
        autocomplete="new-password"
      />

      <label for="role">Quero participar como</label>
      <select id="role" v-model="role">
        <option value="candidato">Candidato(a)</option>
        <option value="tutor">Tutor(a)</option>
        <option value="empresa">Empresa</option>
      </select>

      <button class="button" type="submit" :disabled="loading">
        {{ loading ? 'Criando…' : 'Criar conta' }}
      </button>
    </form>
    <p>Já tem conta? <RouterLink to="/login">Entrar</RouterLink></p>
  </section>
</template>

<style scoped>
.form-card {
  max-width: 460px;
  margin-inline: auto;
}
</style>