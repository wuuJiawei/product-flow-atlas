# 产品流程图册 · Product Flow Atlas

按产品和功能模块整理真实操作录屏。每个模块提供可搜索的离线图册和一张高清总览，保留页面、弹窗、标签切换、操作反馈和长页面的不同段落。

**[在线浏览 Flow Atlas](https://wuujiawei.github.io/product-flow-atlas/)** · [示例路径「查看笔记受限原因」](https://wuujiawei.github.io/product-flow-atlas/flows/xiaohongshu/creator/?paths=2)

**[下载完整图册与技能包](https://github.com/wuuJiawei/product-flow-atlas/archive/refs/heads/main.zip)** · [查看录屏整理技能](skills/juligou-recording-flow/SKILL.md)

解压后双击根目录的 `index.html`。目录和图册均可离线浏览，无需安装依赖。只想看一套时，可在下表中右键单击 HTML 链接，选择“链接另存为”，按链接文字命名后用浏览器打开。

<!-- catalog -->
**2 个产品 · 7 套图册 · 87 组流程 · 664 张截图 · 62 条操作路径**

## 小红书

<p><a href="products/xiaohongshu/creator"><img width="15%" alt="创作者中心" src="products/xiaohongshu/creator/preview.jpg"></a><a href="products/xiaohongshu/buyer"><img width="15%" alt="买手中心" src="products/xiaohongshu/buyer/preview.jpg"></a><a href="products/xiaohongshu/promotion"><img width="15%" alt="薯条推广" src="products/xiaohongshu/promotion/preview.jpg"></a><a href="products/xiaohongshu/orders"><img width="15%" alt="订单中心" src="products/xiaohongshu/orders/preview.jpg"></a><a href="products/xiaohongshu/search"><img width="15%" alt="搜索" src="products/xiaohongshu/search/preview.jpg"></a><a href="products/xiaohongshu/notes"><img width="15%" alt="笔记与作者主页" src="products/xiaohongshu/notes/preview.jpg"></a></p>

| 图册 | 内容 | 离线 HTML | 单张总览 |
| --- | --- | --- | --- |
| 创作者中心 | 15 组 · 128 张 · 13 条路径 | [creator.html](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/xiaohongshu/creator/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/xiaohongshu/creator/overview.jpg) |
| 买手中心 | 15 组 · 126 张 · 3 条路径 | [buyer.html](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/xiaohongshu/buyer/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/xiaohongshu/buyer/overview.jpg) |
| 薯条推广 | 12 组 · 78 张 · 9 条路径 | [promotion.html](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/xiaohongshu/promotion/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/xiaohongshu/promotion/overview.jpg) |
| 订单中心 | 9 组 · 57 张 · 9 条路径 | [orders.html](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/xiaohongshu/orders/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/xiaohongshu/orders/overview.jpg) |
| 搜索 | 9 组 · 56 张 · 8 条路径 | [search.html](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/xiaohongshu/search/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/xiaohongshu/search/overview.jpg) |
| 笔记与作者主页 | 15 组 · 118 张 · 10 条路径 | [notes.html](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/xiaohongshu/notes/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/xiaohongshu/notes/overview.jpg) |

## bilibili

<p><a href="products/bilibili/membership"><img width="15%" alt="会员中心" src="products/bilibili/membership/preview.jpg"></a></p>

| 图册 | 内容 | 离线 HTML | 单张总览 |
| --- | --- | --- | --- |
| 会员中心 | 12 组 · 101 张 · 10 条路径 | [membership.html](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/bilibili/membership/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/product-flow-atlas/main/products/bilibili/membership/overview.jpg) |
<!-- /catalog -->

## 如何查找一段操作

在线版支持按产品筛选、搜索截图和收藏图册。收藏保存在当前浏览器。进入图册后可切换「流程分组」或「操作路径」，复制地址栏链接即可分享当前分组或路径。点开大图后可以左右滑动或用方向键切图。

离线版以小红书创作者中心为例，点击顶部「查看笔记受限原因」，可从作品列表逐步查看违规提示、审核详情和体验调研。也可以直接搜索「感谢反馈」查看提交调研后的画面。

- **按流程**浏览同一业务下的页面，**按时间**还原录屏里的访问顺序。
- 搜索页面名称、编号或时间。点击截图后，用方向键切图，点击「保存截图」下载单张图片。
- 每套图册的 JPG 宽 5664 像素，编号与该套 HTML 一致。HTML 内嵌预览图和原尺寸大图，可单独保存。

## 用自己的录屏制作图册

仓库包含一份 [juligou-recording-flow](skills/juligou-recording-flow) 技能。支持本地技能的助手可以读取其中的 `SKILL.md`，按步骤选帧、去重和标注。也可以直接运行脚本。

准备 Python 3.10 以上版本、Pillow 10.1 以上版本、FFmpeg、ffprobe 和中文字体。macOS 使用冬青黑体简体，Linux 使用 Noto Sans CJK，Windows 使用微软雅黑。以下命令在仓库根目录执行，需将录屏路径改为自己的文件。

```bash
S=skills/juligou-recording-flow
W=$(mktemp -d)
python3 "$S/scripts/recording.py" scan "/path/to/recording.mp4" --work "$W"
```

查看临时目录里的 `overview-*.jpg` 和 `brief-*.jpg`，按 [清单示例](skills/juligou-recording-flow/references/example.json) 编写 `$W/flow.json`。截图和路径引用相同的采样帧号。清单完成后执行以下命令。

```bash
python3 "$S/scripts/recording.py" build "$W/flow.json" --work "$W" --out "$W/result"
```

扫描和生成均在本地运行。选帧和文字标注需要人工或助手审核，脚本没有自动脱敏功能。可用 `python3 skills/juligou-recording-flow/scripts/test_recording.py` 运行合成录屏测试。

## 收录新产品或模块

1. 在 `products/<产品标识>/<模块标识>/` 下放入 `index.html`（技能生成的离线图册）、`overview.jpg`（总览）和 `preview.jpg`（竖版封面）。例如 [小红书 · 订单中心](products/xiaohongshu/orders)。
2. 在 [catalog.json](catalog.json) 添加产品或模块，填写名称、目录标识和模块说明。标识使用小写英文、数字和连字符。可选的 `cover` 数组按左、中、右指定三个截图编号，中间一张放在最前。
3. 运行 `python3 tools/build_catalog.py`，同步更新本页和离线目录。程序从图册中读取日期、分组、截图和路径数量。
4. 发布前检查 HTML 内嵌的原图、预览图、总览和封面。请在生成前遮挡敏感区域，勿将原录屏和临时文件提交到公开仓库。

## 在线版构建与部署

网站使用 VitePress 自定义主题。推送到 `main` 后，[GitHub Actions](https://github.com/wuuJiawei/product-flow-atlas/actions/workflows/pages.yml) 读取公开图册，提取缩略图和原图，生成每套图册的独立页面，再发布到 GitHub Pages。浏览时按需加载图片。构建不会修改离线图册。

本地使用 Node.js 22 和 Python 3，运行以下命令后打开终端打印的网址。

```bash
npm ci
npm run build
npm run preview
```

开发主题时使用 `npm run dev`。更新图册或目录后重启开发服务。构建过程会重建 `site/flows/`、`site/public/screens/` 和主题内的 `catalog.generated.json`，请勿在这些位置存放手写文件。

## 资料说明

本项目独立整理，与收录产品的官方团队无隶属关系。界面、商标和截图中的内容归各自权利人所有。图册只记录当时可见的界面，商品金额、推广预估和示例奖励均以对应画面为准。

公开版对账号标识、订单及收件信息、私人相册、联系人、部分搜索记录和证照等区域作了遮挡，保留了流程所需的公开内容与部分业务数据。仓库不包含源录屏、未遮挡的私有版本或本地凭据。
