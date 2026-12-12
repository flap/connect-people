<script setup>
import { homeFor, session } from '../store'
</script>

<template>
  <section class="hero">
    <h1>Conquiste a vaga desejada com evidências, não com palavras-chave</h1>
    <p>
      O Connect People conecta candidatos, tutores e empresas por meio de
      desafios práticos organizados por nível. Submeta seu repositório, receba
      feedback estruturado e construa um perfil profissional verificável.
    </p>
    <div>
      <RouterLink
        v-if="session.user"
        class="button"
        :to="homeFor(session.user.role)"
      >
        Ir para o meu painel
      </RouterLink>
      <template v-else>
        <RouterLink class="button" to="/cadastro">Criar minha conta</RouterLink>
        <RouterLink class="button button-ghost" to="/login">Já tenho conta</RouterLink>
      </template>
      <RouterLink class="button button-ghost" to="/vagas">Ver vagas</RouterLink>
    </div>
  </section>

  <section aria-labelledby="como-funciona">
    <h2 id="como-funciona">Como funciona</h2>
    <div class="grid grid-3">
      <article class="card">
        <h3>1. Tutores</h3>
        <p>
          Cadastram desafios por nível com critérios claros de avaliação e
          dão feedback estruturado em cada repositório submetido.
        </p>
      </article>
      <article class="card">
        <h3>2. Candidatos</h3>
        <p>
          Montam o perfil profissional (ou informam o LinkedIn), submetem
          desafios do seu nível e evoluem com histórico verificável.
        </p>
      </article>
      <article class="card">
        <h3>3. Empresas</h3>
        <p>
          Buscam profissionais por perfil, nível e skills — com evidências
          práticas — e divulgam vagas para uma comunidade qualificada.
        </p>
      </article>
    </div>
  </section>
</template>