<script setup>
import { computed } from 'vue'
import { useRouter } from 'vue-router'

import { clearSession, homeFor, session } from './store'

const router = useRouter()
const dashboardPath = computed(() => homeFor(session.user?.role))

function logout() {
  clearSession()
  router.push('/')
}
</script>

<template>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
  <header class="topbar">
    <div class="container topbar-inner">
      <RouterLink class="brand" to="/" aria-label="Connect People — início">
        <span class="brand-mark" aria-hidden="true">CP</span>
        Connect People
      </RouterLink>
      <nav aria-label="Navegação principal">
        <RouterLink to="/vagas">Vagas</RouterLink>
        <template v-if="session.user?.role === 'candidato'">
          <RouterLink to="/desafios">Desafios</RouterLink>
          <RouterLink to="/candidato">Meu painel</RouterLink>
        </template>
        <RouterLink v-else-if="session.user" :to="dashboardPath">
          Meu painel
        </RouterLink>
        <template v-if="!session.user">
          <RouterLink to="/login">Entrar</RouterLink>
          <RouterLink class="button button-small" to="/cadastro">Cadastrar</RouterLink>
        </template>
        <template v-else>
          <span class="user-email">{{ session.user.email }}</span>
          <button class="button button-ghost button-small" type="button" @click="logout">
            Sair
          </button>
        </template>
      </nav>
    </div>
  </header>

  <main id="conteudo" class="container">
    <RouterView />
  </main>

  <footer class="footer">
    <div class="container">
      <p>
        Connect People — evidências práticas conectam pessoas a oportunidades.
      </p>
    </div>
  </footer>
</template>

<style scoped>
.topbar {
  background: var(--navy);
  color: var(--white);
  position: sticky;
  top: 0;
  z-index: 10;
}

.topbar-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  min-height: 64px;
  flex-wrap: wrap;
  padding-block: 0.5rem;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 0.6rem;
  color: var(--white);
  font-weight: 700;
  text-decoration: none;
}

.brand-mark {
  background: var(--green);
  color: var(--navy);
  border-radius: 8px;
  padding: 0.2rem 0.45rem;
  font-size: 0.85rem;
  letter-spacing: 0.05em;
}

nav {
  display: flex;
  align-items: center;
  gap: 1rem;
  flex-wrap: wrap;
}

nav a {
  color: var(--light);
  text-decoration: none;
  font-size: 0.95rem;
}

nav a:hover,
nav a:focus-visible {
  color: var(--green);
}

.user-email {
  color: rgba(240, 242, 245, 0.75);
  font-size: 0.85rem;
}

.footer {
  margin-top: 4rem;
  padding: 2rem 0;
  background: var(--navy);
  color: rgba(240, 242, 245, 0.8);
  font-size: 0.9rem;
}
</style>