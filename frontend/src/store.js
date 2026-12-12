import { reactive } from 'vue'

export const session = reactive({
  token: localStorage.getItem('cp_token') || '',
  user: JSON.parse(localStorage.getItem('cp_user') || 'null'),
})

export function saveSession(token, user) {
  session.token = token
  session.user = user
  localStorage.setItem('cp_token', token)
  localStorage.setItem('cp_user', JSON.stringify(user))
}

export function clearSession() {
  session.token = ''
  session.user = null
  localStorage.removeItem('cp_token')
  localStorage.removeItem('cp_user')
}

export function homeFor(role) {
  if (role === 'candidato') return '/candidato'
  if (role === 'tutor') return '/tutor'
  if (role === 'empresa') return '/empresa'
  return '/'
}