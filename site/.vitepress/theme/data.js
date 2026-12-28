import { withBase } from 'vitepress'
import products from './catalog.generated.json'
export { products }
export const repo = 'https://github.com/wuuJiawei/product-flow-atlas'
export const albums = products.flatMap(product => product.modules.map((m, color) => ({
  ...m, product: product.name, color: color % 6,
  shots: m.groups.flatMap(g => g.items),
})))
export const link = album => withBase('/flows/' + album.key + '/')
export const image = (album, number, full = false) =>
  withBase('/screens/' + album.key + '/' + Number(number) + (full ? '-full' : '') + '.jpg')
export function matches(shot, term) {
  return [shot.name, shot.desc, shot.id, shot.time].join(' ').toLowerCase().includes(term)
}
