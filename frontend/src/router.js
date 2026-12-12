import { createRouter, createWebHistory } from 'vue-router'

import { homeFor, session } from './store'
import CandidateView from './views/CandidateView.vue'
import ChallengesView from './views/ChallengesView.vue'
import CompanyView from './views/CompanyView.vue'
import HomeView from './views/HomeView.vue'
import JobsView from './views/JobsView.vue'
import LoginView from './views/LoginView.vue'
import PublicProfileView from './views/PublicProfileView.vue'
import RegisterView from './views/RegisterView.vue'
import TutorView from './views/TutorView.vue'

const routes = [
  { path: '/', name: 'home', component: HomeView },
  { path: '/login', name: 'login', component: LoginView },
  { path: '/cadastro', name: 'register', component: RegisterView },
  { path: '/vagas', name: 'jobs', component: JobsView },
  { path: '/perfil/:id', name: 'profile', component: PublicProfileView, props: true },
  {
    path: '/candidato',
    name: 'candidate',
    component: CandidateView,
    meta: { role: 'candidato' },
  },
  {
    path: '/desafios',
    name: 'challenges',
    component: ChallengesView,
    meta: { role: 'candidato' },
  },
  {
    path: '/tutor',
    name: 'tutor',
    component: TutorView,
    meta: { role: 'tutor' },
  },
  {
    path: '/empresa',
    name: 'company',
    component: CompanyView,
    meta: { role: 'empresa' },
  },
  { path: '/:pathMatch(.*)*', redirect: '/' },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to) => {
  const requiredRole = to.meta.role
  if (!requiredRole) return true
  if (!session.token) return { name: 'login', query: { redirect: to.fullPath } }
  if (session.user?.role !== requiredRole) return { path: homeFor(session.user?.role) }
  return true
})

export default router