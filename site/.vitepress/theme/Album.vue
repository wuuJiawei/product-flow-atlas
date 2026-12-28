<script setup>
import { computed, ref, onMounted, nextTick, watch } from 'vue'
import { ArrowLeft, ArrowRight, Download, X, ChevronDown, ZoomIn, ZoomOut } from '@lucide/vue'
import { matches, image } from './data'

const props = defineProps({ album: Object, term: String })
const emit = defineEmits(['clear'])
const m = props.album
const mode = ref('groups'), active = ref(0)
const paths = m.paths.map(([title, ids, names], n) => ({
  title, index: String(n + 1).padStart(2, '0'),
  items: ids.map((id,i) => ({...m.shots.find(s => +s.id === id), step: names[i]}))
}))
const sections = computed(() => mode.value === 'groups' ? m.groups : paths)
const results = computed(() => {
  const q = props.term
  if (!q) return []
  if ((m.product + m.name + m.description).toLowerCase().includes(q)) return m.shots
  const related = new Set([...m.groups,...paths]
    .filter(g => g.title.toLowerCase().includes(q)).flatMap(g => g.items.map(s => s.id)))
  return m.shots.filter(s => related.has(s.id) || matches(s,q))
})
const section = computed(() => props.term ? { title:'搜索结果',items:results.value } : sections.value[active.value])
function select(tab, index) {
  emit('clear')
  mode.value = tab
  active.value = index
  const url = new URL(location.href)
  url.search = '?' + tab + '=' + (index+1)
  history.replaceState(history.state, '', url)
  window.scrollTo(0,0)
}
onMounted(() => {
  const params = new URLSearchParams(location.search)
  if (params.has('paths') && paths.length) mode.value = 'paths'
  const index = Number(params.get(mode.value)) - 1
  if (sections.value[index]) active.value = index
})
const shown = ref(false), dialog = ref(), position = ref(0), zoom = ref(false)
const shot = computed(() => section.value.items[position.value])
const total = computed(() => section.value.items.length)
function move(n) {
  position.value = (n + total.value) % total.value
  zoom.value = false
}
async function open(n) {
  move(n)
  shown.value = true
  await nextTick()
  dialog.value.showModal()
}
let start
function swipe(e) {
  const dx = e.changedTouches[0].clientX - start
  if (Math.abs(dx)>55 && !zoom.value) move(position.value + (dx<0?1:-1))
}
watch(section, () => { position.value = 0 })
</script>
<template>
  <main class="shell detail">
    <div class="heading">
      <div><h1>{{ m.name }}</h1><p>{{ m.product }} · {{ m.count }} 张截图 · {{ m.date }} 录制</p></div>
      <a class="overview" :href="'https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/'+m.key+'/overview.jpg'" target="_blank"><Download/>高清总览</a>
    </div>
    <div class="reader">
      <aside>
        <div class="switch">
          <button :aria-pressed="mode==='groups'" @click="select('groups',0)">流程分组</button>
          <button v-if="paths.length" :aria-pressed="mode==='paths'" @click="select('paths',0)">操作路径</button>
        </div>
        <div class="chapters">
          <button v-for="(g,i) in sections" :key="i" :class="{active:!term && active===i}" @click="select(mode,i)">
            <b>{{ g.index }}</b>{{ g.title }}</button>
        </div>
        <label class="select"><select :value="active" aria-label="选择章节" @change="select(mode,Number($event.target.value))">
          <option v-for="(g,i) in sections" :key="i" :value="i">{{ g.index }}　{{ g.title }}</option>
        </select><ChevronDown/></label>
      </aside>
      <section>
        <h2>{{ section.title }} <small>{{ total }} 张</small><button v-if="term" @click="select(mode,active)">退出搜索</button></h2>
        <p v-if="section.summary">{{ section.summary }}</p>
        <div v-if="!total" class="empty">没有匹配的截图<button @click="select(mode,active)">返回图册</button></div>
        <div class="shots">
          <button v-for="(s,i) in section.items" :key="s.id+'-'+i" @click="open(i)">
            <img :src="image(m,s.id)" :alt="s.name" loading="lazy">
            <strong><b>{{ s.step ? i+1 : s.id }}</b>{{ s.step || s.name }}</strong>
            <span>{{ s.desc }}</span>
          </button>
        </div>
        <div v-if="!term" class="pager">
          <button v-if="active" @click="select(mode,active-1)"><ArrowLeft/>上一组</button>
          <button v-if="active+1<sections.length" @click="select(mode,active+1)">下一组<ArrowRight/></button>
        </div>
      </section>
    </div>
    <dialog ref="dialog" @close="shown=false" @click.self="dialog.close()" @keydown.left.prevent="move(position-1)" @keydown.right.prevent="move(position+1)">
      <template v-if="shot">
        <div class="actions">
          <span>{{ position+1 }} / {{ total }}</span>
          <button aria-label="切换缩放" @click="zoom=!zoom"><ZoomOut v-if="zoom"/><ZoomIn v-else/></button>
          <a :href="image(m,shot.id,true)" :download="m.name+'-'+shot.id+'.jpg'" aria-label="保存截图"><Download/></a>
          <button aria-label="关闭" autofocus @click="dialog.close()"><X/></button>
        </div>
        <button class="prev" aria-label="上一张" @click="move(position-1)"><ArrowLeft/></button>
        <div v-if="shown" class="viewer" :class="{zoom}" @touchstart="start=$event.touches[0].clientX" @touchend="swipe">
          <img :src="image(m,shot.id,true)" :alt="shot.name" @click="zoom=!zoom">
        </div>
        <button class="next" aria-label="下一张" @click="move(position+1)"><ArrowRight/></button>
        <div class="caption"><strong>{{ shot.id }}　{{ shot.name }}</strong><span>{{ shot.time }}</span><p>{{ shot.desc }}</p></div>
      </template>
    </dialog>
  </main>
</template>
