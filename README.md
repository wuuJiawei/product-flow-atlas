# 小红书操作流程图册

从 6 段小红书 App 操作录屏中，整理了 **75 组流程、563 张截图和 52 条操作路径**。截图包含弹窗、标签切换、操作反馈和长页面的不同段落。

**[下载完整图册与技能包](https://github.com/wuuJiawei/xiaohongshu-flows/archive/refs/heads/main.zip)** · [查看录屏整理技能](skills/juligou-recording-flow/SKILL.md)

解压后双击根目录的 `index.html`。目录和图册均可离线浏览，无需安装依赖。只想看一套时，可在下表中右键单击 HTML 链接，选择“链接另存为”，按链接文字命名后用浏览器打开。

<p><a href="albums/creator"><img width="15%" alt="创作者中心" src="previews/creator.jpg"></a><a href="albums/buyer"><img width="15%" alt="买手中心" src="previews/buyer.jpg"></a><a href="albums/promotion"><img width="15%" alt="薯条推广" src="previews/promotion.jpg"></a><a href="albums/orders"><img width="15%" alt="订单中心" src="previews/orders.jpg"></a><a href="albums/search"><img width="15%" alt="搜索" src="previews/search.jpg"></a><a href="albums/notes"><img width="15%" alt="笔记与作者主页" src="previews/notes.jpg"></a></p>

| 图册 | 内容 | 离线 HTML | 单张总览 |
| --- | --- | --- | --- |
| 创作者中心 | 15 组 · 128 张 · 13 条路径 | [creator.html](https://raw.githubusercontent.com/wuuJiawei/xiaohongshu-flows/main/albums/creator/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/xiaohongshu-flows/main/albums/creator/overview.jpg) |
| 买手中心 | 15 组 · 126 张 · 3 条路径 | [buyer.html](https://raw.githubusercontent.com/wuuJiawei/xiaohongshu-flows/main/albums/buyer/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/xiaohongshu-flows/main/albums/buyer/overview.jpg) |
| 薯条推广 | 12 组 · 78 张 · 9 条路径 | [promotion.html](https://raw.githubusercontent.com/wuuJiawei/xiaohongshu-flows/main/albums/promotion/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/xiaohongshu-flows/main/albums/promotion/overview.jpg) |
| 订单中心 | 9 组 · 57 张 · 9 条路径 | [orders.html](https://raw.githubusercontent.com/wuuJiawei/xiaohongshu-flows/main/albums/orders/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/xiaohongshu-flows/main/albums/orders/overview.jpg) |
| 搜索 | 9 组 · 56 张 · 8 条路径 | [search.html](https://raw.githubusercontent.com/wuuJiawei/xiaohongshu-flows/main/albums/search/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/xiaohongshu-flows/main/albums/search/overview.jpg) |
| 笔记与作者主页 | 15 组 · 118 张 · 10 条路径 | [notes.html](https://raw.githubusercontent.com/wuuJiawei/xiaohongshu-flows/main/albums/notes/index.html) | [总览 JPG](https://raw.githubusercontent.com/wuuJiawei/xiaohongshu-flows/main/albums/notes/overview.jpg) |

## 如何查找一段操作

以创作者中心为例，点击顶部「查看笔记受限原因」，可从作品列表逐步查看违规提示、审核详情和体验调研。也可以直接搜索「感谢反馈」查看提交调研后的画面。

- **按流程**浏览同一业务下的页面，**按时间**还原录屏里的访问顺序。
- 搜索页面名称、编号或时间。点击截图后，用方向键切图，点击「保存截图」下载单张图片。
- 每套图册的 JPG 宽 5664 像素，编号与该套 HTML 一致。HTML 内嵌预览图和 1206 × 2622 的大图，可单独保存。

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

## 资料说明

本项目独立整理，与小红书官方无隶属关系。界面、商标和截图中的内容归各自权利人所有。图册只记录当时可见的界面，商品金额、推广预估和示例奖励均以对应画面为准。

公开版对账号标识、订单及收件信息、私人相册、联系人、部分搜索记录和证照等区域作了遮挡，保留了流程所需的公开内容与部分业务数据。仓库不包含源录屏、未遮挡的私有版本或本地凭据。
