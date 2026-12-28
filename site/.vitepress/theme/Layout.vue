<script setup>
import { computed, ref, onMounted, onUnmounted, watch } from 'vue'
import { useData, withBase } from 'vitepress'
import { Search, X, Bookmark, LayoutGrid, List, ChevronDown, ArrowUpRight, Images, Route } from '@lucide/vue'
import { albums, products, link, matches, repo, image } from './data'
import Album from './Album.vue'

const { frontmatter, page } = useData()
const current = computed(() => albums.find(m => m.key === frontmatter.value.album))
const query = ref(''), field = ref(), product = ref(''), list = ref(false)
const saved = ref([]), favorites = ref(false)
const term = computed(() => query.value.trim().toLowerCase())
const visible = computed(() => albums.filter(m =>
  (!favorites.value || saved.value.includes(m.key)) && (!product.value || product.value === m.product) &&
  ([m.product, m.name, m.description, ...m.groups.map(g => g.title), ...m.paths.map(p => p[0])]
    .join(' ').toLowerCase().includes(term.value) || m.shots.some(s => matches(s, term.value)))))
const count = computed(() => visible.value.reduce((n, m) => n + m.count, 0))
function star(key) {
  saved.value = saved.value.includes(key) ? saved.value.filter(k => k !== key) : [...saved.value,key]
  try { localStorage.setItem('atlas-stars', JSON.stringify(saved.value)) } catch {}
}
function shortcut(e) {
  if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k' && !document.querySelector('dialog[open]')) {
    e.preventDefault()
    field.value?.select()
  }
}
function reset() {
  query.value = product.value = ''
  favorites.value = false
}
function readQuery() {
  query.value = current.value ? new URLSearchParams(location.search).get('q') || '' : ''
}
watch(current, readQuery)
watch(query, value => {
  if (!current.value) return
  const url = new URL(location.href)
  if (value.trim()) url.searchParams.set('q', value)
  else url.searchParams.delete('q')
  history.replaceState(history.state, '', url)
})
onMounted(() => {
  readQuery()
  try { saved.value = JSON.parse(localStorage.getItem('atlas-stars')) || [] } catch {}
  window.addEventListener('keydown', shortcut)
})
onUnmounted(() => window.removeEventListener('keydown', shortcut))
</script>

<template>
  <header class="top"><div class="shell bar">
    <a class="brand" :href="withBase('/')" @click="reset"><img :src="withBase('/mark.svg')" alt="">Flow Atlas</a>
    <nav v-if="!current">
      <button :class="{on:!favorites}" @click="reset">图册库</button>
      <button :class="{on:favorites}" @click="favorites=true">我的收藏</button>
    </nav>
    <a v-else class="back" :href="withBase('/')">返回图册库</a>
    <label class="search"><Search/><input ref="field" v-model="query" :placeholder="current?'搜索截图、操作或编号':'搜索产品、模块或截图'" @keydown.esc="query=''">
      <button v-if="query" aria-label="清空搜索" @click="query=''"><X/></button><kbd v-else>⌘ K</kbd>
    </label>
    <a class="git" :href="repo" target="_blank" rel="noopener" aria-label="GitHub 仓库">GitHub <ArrowUpRight/></a>
  </div></header>
  <main v-if="page.isNotFound" class="shell empty">未找到该图册<a :href="withBase('/')">返回图册库</a></main>
  <Album v-else-if="current" :key="current.key" :album="current" :term="term" @clear="query=''"/>
  <main v-else class="shell home">
    <div class="heading">
      <div>
        <h1>{{ favorites ? '我的收藏' : '产品流程图册' }}</h1>
        <p>{{ visible.length }} 套图册，收录 {{ count }} 张界面截图{{ favorites ? ' · 仅保存在当前浏览器' : '' }}</p>
      </div>
      <div class="controls">
        <label class="select"><select v-model="product" aria-label="筛选产品"><option value="">全部产品</option>
          <option v-for="p in products" :key="p.id">{{ p.name }}</option></select><ChevronDown/></label>
        <div class="switch">
          <button :aria-pressed="!list" aria-label="网格视图" @click="list=false"><LayoutGrid/></button>
          <button :aria-pressed="list" aria-label="列表视图" @click="list=true"><List/></button>
        </div>
      </div>
    </div>
    <div v-if="!visible.length" class="empty">
      {{ favorites && !saved.length ? '点击图册旁的书签，即可收藏到这里。' : '没有匹配的图册' }}
      <button @click="reset">查看全部图册</button>
    </div>
    <div class="cards" :class="{list}">
      <article v-for="m in visible" :key="m.key">
        <a :href="link(m) + (term ? '?q=' + encodeURIComponent(query) : '')" :aria-label="m.product+' '+m.name">
          <div class="cover" :class="'tone'+m.color">
            <img v-for="(id,i) in m.cover" :key="i" :src="image(m,id)" alt="" loading="lazy">
          </div>
          <div class="info">
            <div class="app" :class="{red:m.product==='小红书'}">{{ m.product.slice(0,3) }}</div>
            <div><h2>{{ m.name }}</h2><div class="stats">{{ m.product }}<span/> <Images/>{{ m.count }} 张截图<span/><Route/>{{ m.paths.length }} 条路径</div></div>
          </div>
          <p v-if="list">{{ m.description }}</p>
        </a>
        <button class="star" :aria-pressed="saved.includes(m.key)" :aria-label="'收藏'+m.name" @click="star(m.key)"><Bookmark/></button>
      </article>
    </div>
  </main>
  <footer class="shell"><span>Flow Atlas</span><a :href="repo+'/tree/main/skills/juligou-recording-flow'" target="_blank">录屏整理技能 <ArrowUpRight/></a>
    <a :href="repo+'/archive/refs/heads/main.zip'">下载离线版 <ArrowUpRight/></a></footer>
</template>
