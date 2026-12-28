import { defineConfig } from 'vitepress'

export default defineConfig({
  title: 'Flow Atlas',
  description: '从真实录屏中浏览产品页面、交互状态和完整操作路径。',
  base: '/product-flow-atlas/',
  lang: 'zh-CN',
  appearance: false,
  head: [['link', {rel:'icon', href:'/product-flow-atlas/mark.svg'}]]
})
