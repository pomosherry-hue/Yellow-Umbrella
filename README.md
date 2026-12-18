# 咪咪和小刺猬的黄色雨伞 · Yellow Umbrella

A bilingual (Chinese–English) read-aloud picture book about a little hedgehog and his yellow umbrella. By 晨霞子.

**[打开绘本 · Read and listen](https://pomosherry-hue.github.io/Yellow-Umbrella/)**

扫码听中英文故事 · Scan to listen in Mandarin and English.

![QR code](qr.svg)

- `index.html` — the book: 8 pages, narration, sentence highlighting, vocabulary, questions
- `images/` — page illustrations
- `audio/` — Mandarin and English narration (zh0–zh7, en0–en7)

小刺猬 · 晨霞子

## 绘本 02 · 蓝色的海洋 · The Little Hedgehog's Blue Ocean

小刺猬绘本系列第 02 册：小刺猬和蓝色海洋（色彩：蓝色的变化；情感：宁静）。中英双语。
Book 02 of the series: the little hedgehog and the blue ocean (colour: shades of blue; feeling: calm). Bilingual.

**[打开绘本 02 · Read Book 02](https://pomosherry-hue.github.io/Yellow-Umbrella/blue-ocean/)**

- `blue-ocean/index.html` — the book: 8 pages, narration, vocabulary, questions
- `blue-ocean/images/` — page illustrations (s1–s8)
- `blue-ocean/audio/` — Mandarin and English narration (zh0–zh7, en0–en7). All 16 narration clips are complete, recorded with HeyGen (Mandarin: Xiulan - Warm & Kind; English: Hallie - Gentle & Expressive).

## 咪咪和小刺猬绘本系列 · 12 册 · Mimi and the Little Hedgehog picture-book series

- 绘本 01 · 咪咪和小刺猬的黄色雨伞 — [https://pomosherry-hue.github.io/Yellow-Umbrella/](https://pomosherry-hue.github.io/Yellow-Umbrella/)
- 绘本 02 · 蓝色的海洋 — [https://pomosherry-hue.github.io/Yellow-Umbrella/blue-ocean/](https://pomosherry-hue.github.io/Yellow-Umbrella/blue-ocean/)
- 绘本 03 · 红苹果的秘密 — [https://pomosherry-hue.github.io/Yellow-Umbrella/red-apple/](https://pomosherry-hue.github.io/Yellow-Umbrella/red-apple/)
- 绘本 04 · 绿色的小花园 — [https://pomosherry-hue.github.io/Yellow-Umbrella/green-garden/](https://pomosherry-hue.github.io/Yellow-Umbrella/green-garden/)
- 绘本 05 · 蝴蝶的彩色翅膀 — [https://pomosherry-hue.github.io/Yellow-Umbrella/butterfly-wings/](https://pomosherry-hue.github.io/Yellow-Umbrella/butterfly-wings/)
- 绘本 06 · 白雪真的只是白色吗 — [https://pomosherry-hue.github.io/Yellow-Umbrella/white-snow/](https://pomosherry-hue.github.io/Yellow-Umbrella/white-snow/)
- 绘本 07 · 紫色的黄昏 — [https://pomosherry-hue.github.io/Yellow-Umbrella/purple-dusk/](https://pomosherry-hue.github.io/Yellow-Umbrella/purple-dusk/)
- 绘本 08 · 寻找彩虹 — [https://pomosherry-hue.github.io/Yellow-Umbrella/rainbow-search/](https://pomosherry-hue.github.io/Yellow-Umbrella/rainbow-search/)
- 绘本 09 · 湖水里的另一个世界 — [https://pomosherry-hue.github.io/Yellow-Umbrella/lake-reflection/](https://pomosherry-hue.github.io/Yellow-Umbrella/lake-reflection/)
- 绘本 10 · 温暖的小屋 — [https://pomosherry-hue.github.io/Yellow-Umbrella/warm-cabin/](https://pomosherry-hue.github.io/Yellow-Umbrella/warm-cabin/)
- 绘本 11 · 花儿们的音乐会 — [https://pomosherry-hue.github.io/Yellow-Umbrella/flower-concert/](https://pomosherry-hue.github.io/Yellow-Umbrella/flower-concert/)
- 绘本 12 · 美丽的世界 — [https://pomosherry-hue.github.io/Yellow-Umbrella/beautiful-world/](https://pomosherry-hue.github.io/Yellow-Umbrella/beautiful-world/)

绘本 03–12 每册包含 `index.html`、`images/s1–s8.jpg` 和 `audio/`（中英文故事朗读 zh0–zh7、en0–en7，HeyGen 配音）；咪咪问答和词语卡片使用设备朗读。

## 朗读视频 · Read-along videos（小程序 / 网站 / 视频号）

12 本绘本各有一个竖屏朗读视频（1080×1920）：`videos/book01.mp4` … `videos/book12.mp4`，清单和时长在 `videos/videos.json`。
每本：封面 → 8 页（先读中文、再读英文，读到的那段高亮）→ 咪咪问（问题、想一想、答案）→ 结尾。01、02 的咪咪问有配音，03–12 目前只有文字。

重新生成某一本（例如补了咪咪提问配音后）：

```
python3 tools/make_book_video.py white-snow videos/book06.mp4 06 白雪真的只是白色吗 4
```
