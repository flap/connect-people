<script setup>
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'

import { api } from '../api'
import { homeFor, saveSession } from '../store'

const router = useRouter()
const route = useRoute()
const email = ref('')
const password = ref('')
const error = ref('')
const loading = ref(false)

async function submit() {
  error.value = ''
  loading.value = true
  try {
    const data = await api.login(email.value, password.value)
    saveSession(data.access_token, data.user)
    const target = route.query.redirect || homeFor(data.user.role)
    router.push(target)
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <section class="card form-card">
    <h1>Entrar</h1>
    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <form @submit.prevent="submit">
      <label for="email">E-mail</label>
      <input id="email" v-model="email" type="email" required autocomplete="email" />

      <label for="password">Senha</label>
      <input
        id="password"
        v-model="password"
        type="password"
        required
        autocomplete="current-password"
      />

      <button class="button" type="submit" :disabled="loading">
        {{ loading ? 'Entrando…' : 'Entrar' }}
      </button>
    </form>
    <p>Não tem conta? <RouterLink to="/cadastro">Cadastre-se</RouterLink></p>
  </section>
</template>

<style scoped>
.form-card {
  max-width: 460px;
  margin-inline: auto;
}
</style>