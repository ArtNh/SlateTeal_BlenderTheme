<div align="center">

# Slate&Teal · Blender Theme & Node Grid

### 冷灰石板 × 冰青玻璃 —— 一套让 Blender 安静下来的配色，和一张让节点编辑器清爽起来的网格。
### Slate gray meets ice-cyan glass — a calmer Blender palette, and a cleaner grid for your node editors.

![Blender](https://img.shields.io/badge/Blender-4.5%2B-orange?logo=blender)
![Version](https://img.shields.io/badge/Theme-Liquid%20Glass%20Dark-35D6E8)
![Add-on](https://img.shields.io/badge/Add--on-Node%20Grid-6FE39A)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)

<br>

<a href="#english"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-Switch%20Language-F26D7D?style=for-the-badge" alt="Switch to English"></a>
<a href="#chinese"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-%E5%88%87%E6%8D%A2%E8%AF%AD%E8%A8%80-35D6E8?style=for-the-badge" alt="切换到中文"></a>

<br>

<img src="screenshots/06-multi-editor-overview.jpg" alt="Slate&Teal 四编辑器总览" width="900">

</div>

---

<a name="chinese"></a>

# 🇨🇳 中文

## 📖 目录

- [关于本项目](#zh-about)
- [视觉画廊](#zh-gallery)
- [核心特性](#zh-features)
- [主题设计](#zh-design)
- [节点栅格插件](#zh-addon)
- [安装指南](#zh-install)
- [使用说明](#zh-usage)
- [常见问题](#zh-faq)
- [作者与许可](#zh-credits)

---

<a name="zh-about"></a>

## ✨ 关于本项目

Slate&Teal 是一套为 Blender 4.5 打造的**界面主题 + 节点编辑器网格插件**组合。主题内部名为 **Liquid Glass Dark**：以冷调石板灰为底，冰青（ice-cyan）作为选中与活跃状态的强调色，辅以珊瑚粉、薄荷绿、琥珀金区分不同语义（轴向、状态、几何元素）。它覆盖 Blender 的几乎所有编辑器和面板，连骨骼配色组、集合色标、字体阴影都逐一设定，目标是让长时间盯着界面的眼睛**少一点噪点，多一点秩序**。

配套的 **节点栅格插件**解决一个很具体的痛点：Blender 节点编辑器默认是点阵背景，缩放后细碎的散点既不好读也不够"工程感"。插件把它换成**规则网格线** —— 线条随缩放自然过渡，视觉上像换了一张底图，而不是在旧底图上又糊了一层。

两者不是必须绑定的：只装主题也能得到完整的冷灰冰青界面；只装插件也能在任何主题下获得网格。但**一起装**，才是设计者原本设想的模样。

<a name="zh-gallery"></a>

## 📸 视觉画廊

### 01 · 布局工作区

<img src="screenshots/01-layout-workspace.jpg" alt="Layout 工作区" width="800">

> 冷灰视口、冰青选中描边、收敛到低饱和的各种图标。右侧 N 面板与属性面板的层次感来自统一的圆角与细微的明暗起伏。

### 02 · 动画工作区

<img src="screenshots/02-animation-workspace.jpg" alt="Animation 工作区" width="800">

> 摄像机预览、3D 视图、Dope Sheet 与 Timeline 同屏。时间轴上的当前帧、关键帧、预览范围各有各的颜色，动画信息一眼可分。

### 03 · 着色节点

<img src="screenshots/03-shading-node-grid.jpg" alt="Shading 节点网格" width="800">

> 插件上场 —— 原生点阵变成细密网格，材质节点与连线浮在规则的坐标纸上。中文界面下同样清晰。

### 04 · 几何节点

<img src="screenshots/04-geometry-nodes-grid.jpg" alt="Geometry Nodes 节点网格" width="800">

> 左上角 Spreadsheet 与下方几何节点编辑器。网格线让"输入几何数据 → 输出几何数据"的连接关系更容易沿着坐标去读。

### 05 · 合成节点

<img src="screenshots/05-compositing-grid.jpg" alt="Compositing 节点网格" width="800">

> 合成节点编辑器中，网格同样生效。不同类型的节点（渲染层、合成、查看器、缩放）沿用主题定义的分类色，冷暖分明。

### 06 · 多编辑器总览

<img src="screenshots/06-multi-editor-overview.jpg" alt="四编辑器总览" width="800">

> 四分割布局里，三个节点编辑器共享同一种网格语言，右下 3D 视图保持同一套冷灰调 —— 这是整套设计最接近"完整"的一张图。

<a name="zh-features"></a>

## 🔥 核心特性

| 特性 | 说明 |
| --- | --- |
| 🎨 全编辑器覆盖 | 覆盖 3D 视图、大纲、属性、节点编辑器、曲线/动作/Dope Sheet、UV、视频序列、文本编辑器、控制台、偏好设置等 |
| 🧊 冰青强调色 | 选中物体、活动物体、大纲高亮、滑块统一使用冰青色系 |
| 🩷 语义配色 | X/Y/Z 轴分别为珊瑚 / 薄荷 / 天蓝；错误、警告、成功各有独立色 |
| 🦴 骨骼与色标 | 内置 20 套骨骼配色组、8 个集合色标、9 个片段色标 |
| 🔲 节点网格 | 把节点编辑器的点阵背景换成清爽的规则网格，缩放时自然过渡 |
| 🌐 双语界面友好 | 截图同时验证英文与中文界面下的表现 |

<a name="zh-design"></a>

## 🎨 主题设计

### 配色哲学

整体是"低饱和背景 + 高辨识强调"的两层结构。背景收敛在 `#141619`–`#2A2D32` 的冷灰带里，把注意力让给内容；强调色只在**被选中、被激活、被标记**时出现。这样界面不会用颜色抢戏，但你需要的信息永远跳得出来。

### 主色板

| 色值 Hex | 用途 | 说明 |
| --- | --- | --- |
| `#141619` | 3D 视图渐变底色 | 最深的冷灰，视口的"夜空" |
| `#17191C` / `#1C1E22` | 面板与编辑器背景 | 主体背景层 |
| `#23262B` / `#2C3035` | 面板背 / 面板头 | 让分区有轻微起伏 |
| `#2A2D32` | 控件底色 | 按钮、输入框的"石面" |
| `#35D6E8` | 主强调 / 选中 / 滑块 | 整套主题的冰青心脏 |
| `#2A8A9C` | 控件选中态 | 深一档的青，用于按下状态 |
| `#5FE6F2` / `#7FEEFF` | 顶点选中 / 活动物体 | 更亮的青，留给最活跃的对象 |
| `#F26D7D` | X 轴 / 自动关键帧 / 错误 | 珊瑚红 |
| `#6FE39A` | Y 轴 / gizmo / 当前帧之后 | 薄荷绿 |
| `#6FA8FF` | Z 轴 | 天蓝 |
| `#FFB84D` | 选中边 / 面点 / 强调标记 | 琥珀金 |
| `#E3E8ED` / `#F4F8FB` | 正文 / 高亮文字 | 冷白，长时间阅读不刺眼 |
| `#5C6B78` | 节点网格色 | 节点画布上网格线的颜色 |

<a name="zh-addon"></a>

## 🔲 节点栅格插件

插件的名字是 **Liquid Glass · 节点栅格线**，面向 Blender 4.5 及以上版本。它的职责只有一件：把节点编辑器里细碎的点阵背景，换成横竖分明的规则网格。

网格线的颜色跟随主题走 —— 换主题时，网格也会一起换色。缩放时线条会像原生点阵一样自然淡入淡出，不会出现突兀的跳变。启用和停用都很干净，不会在 Blender 里留下残余设置。

在 Shading、Geometry Nodes、Compositing 里，它让节点与连线浮在一张"坐标纸"上，连接关系更容易顺着网格去读。

<a name="zh-install"></a>

## 🚀 安装指南

### ① 安装主题

1. 打开 `Edit › Preferences…`（macOS 为 `Blender › Preferences…`）。
2. 左侧选择 **Themes**，点击右上角 **Install…**。
3. 选择 `Slate&Teal4.5.xml`。
4. 在下拉框中选择 **Liquid Glass Dark**。若出现 `.001` 后缀，选最新的那个。
5. 立即生效，无需重启。

> ✅ **成功标志：** 3D 视口变成冷灰底，选中物体描边为冰青，大纲选中行不再是橙色。

### ② 安装节点栅格插件

1. `Edit › Preferences… › Add-ons`，点击 **Install from Disk…**（4.x 部分版本显示为 **Install…**）。
2. 选择 `Slate&Teal_node_grid.py`。
3. 在插件列表中勾选 **Liquid Glass · 节点栅格线**。
4. 打开任意节点编辑器（Shading / Geometry Nodes / Compositing），点阵即变为网格。

> 💡 插件不会改动任何 Blender 自带文件；禁用插件即可完全恢复原样。

<a name="zh-usage"></a>

## 🎮 使用说明

| 场景 | 说明 |
| --- | --- |
| 只想换配色 | 只装主题即可，3 分钟搞定 |
| 只想换节点背景 | 只装插件即可，任何主题下都生效 |
| 完整体验 | 两个都装；建议先装主题再装插件 |
| 恢复原生 | 禁用插件；主题则在 Themes 里切回默认 |

**适用编辑器：** 着色节点、几何节点、合成节点，以及其他节点类编辑器。

<a name="zh-faq"></a>

## ❓ 常见问题

<details>
<summary><b>这个 4.5 主题能用在 Blender 5.x 吗？</b></summary>

本仓库只提供标注为 4.5 的主题文件。Blender 5.x 的主题结构与 4.5 不同，直接套用会有部分颜色不生效。**5.x 请使用对应版本的主题文件**（本仓库未收录）。
</details>

<details>
<summary><b>装了主题，为什么节点编辑器还是点阵？</b></summary>

主题只负责配色。要点阵变网格，需要另外安装 `Slate&Teal_node_grid.py`。
</details>

<details>
<summary><b>启用插件后没有变化？</b></summary>

请确认处在 Shading / Geometry Nodes / Compositing 等节点编辑器中（普通 3D 视图不会出现网格）；如仍未显示，切换工作区试试，或重启 Blender。
</details>

<a name="zh-credits"></a>

## 🙏 作者与许可

由 **[ArtNh](https://github.com/ArtNh)** 为 Blender 4.5 制作。截图摄于 Blender 4.5.16 LTS（英文与中文界面）。本仓库目前未声明开源协议；如欲商用或再分发，请先联系作者。

---

<div align="center">

**如果这套配色让你的 Blender 安静了一点，那就是它存在的意义。**

<a href="#english"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-Switch%20Language-F26D7D?style=for-the-badge" alt="Switch to English"></a>

⭐ [Star](https://github.com/ArtNh/SlateTeal_BlenderTheme) · 🐛 [Issue](https://github.com/ArtNh/SlateTeal_BlenderTheme/issues) · 💬 [Feedback](https://github.com/ArtNh/SlateTeal_BlenderTheme/issues/new)

</div>

---

<a name="english"></a>

# 🇬🇧 English

## 📖 Table of Contents

- [About](#en-about)
- [Gallery](#en-gallery)
- [Features](#en-features)
- [Theme Design](#en-design)
- [Node Grid Add-on](#en-addon)
- [Installation](#en-install)
- [Usage](#en-usage)
- [FAQ](#en-faq)
- [Credits & License](#en-credits)

---

<a name="en-about"></a>

## ✨ About

Slate&Teal is a **UI theme + node-editor grid add-on** pair crafted for Blender 4.5. The theme, internally named **Liquid Glass Dark**, builds on cool slate grays with ice-cyan accents for selection and active states, plus coral, mint, and amber for semantic cues (axes, statuses, geometry elements). It covers nearly every editor and panel in Blender — down to bone color sets, collection tags, and font shadows — with one goal: **less noise, more order** for eyes that spend long hours in the interface.

Its companion **Node Grid add-on** solves a very specific itch: Blender's node editors draw a dot-grid backdrop that turns into visual static when you zoom. This add-on replaces it with **clean grid lines** that fade naturally as you zoom — it reads like a different backdrop, not a layer glued on top of the old one.

They work independently — the theme alone gives you the full slate-and-cyan UI; the add-on alone gives you grids under any theme — but **together** is how they were meant to be seen.

<a name="en-gallery"></a>

## 📸 Gallery

### 01 · Layout Workspace

<img src="screenshots/01-layout-workspace.jpg" alt="Layout workspace" width="800">

> The cool-gray viewport, ice-cyan selection outline, and desaturated icons. The N-panel and Properties share one rounding language and subtle tonal depth.

### 02 · Animation Workspace

<img src="screenshots/02-animation-workspace.jpg" alt="Animation workspace" width="800">

> Camera view, 3D viewport, Dope Sheet, and Timeline on one screen. Playhead, keyframes, and preview range each get their own hue, so the timeline reads at a glance.

### 03 · Shader Nodes

<img src="screenshots/03-shading-node-grid.jpg" alt="Shading node grid" width="800">

> The add-on steps in: native dots become a fine grid, and material nodes float on proper graph paper. Equally legible under a Chinese UI.

### 04 · Geometry Nodes

<img src="screenshots/04-geometry-nodes-grid.jpg" alt="Geometry nodes grid" width="800">

> The Spreadsheet above and the Geometry Nodes editor below. The grid makes it easier to trace the Group Input → Group Output flow along a coordinate system.

### 05 · Compositing Nodes

<img src="screenshots/05-compositing-grid.jpg" alt="Compositing node grid" width="800">

> The grid applies to the Compositor too. Node categories (Render Layers, Composite, Viewer, Scale) keep the theme's semantic colors, warm and cool kept apart.

### 06 · Multi-Editor Overview

<img src="screenshots/06-multi-editor-overview.jpg" alt="Multi-editor overview" width="800">

> In a quad layout, three node editors share one grid language while the 3D viewport holds the same cool-gray tone — the closest thing to a "complete picture" of this design.

<a name="en-features"></a>

## 🔥 Features

| Feature | Description |
| --- | --- |
| 🎨 All editors covered | 3D Viewport, Outliner, Properties, Node Editors, Graph/NLA/Dope Sheet, UV, Sequencer, Text Editor, Console, Preferences and more |
| 🧊 Ice-cyan accents | Selection, active object, outliner highlight and sliders share one ice-cyan family |
| 🩷 Semantic colors | X/Y/Z axes map to coral / mint / sky; errors, warnings and successes get distinct hues |
| 🦴 Bones & tags | 20 bone color sets, 8 collection tags, 9 strip color tags |
| 🔲 Node grid | Replaces native node-editor dots with clean grid lines that fade naturally on zoom |
| 🌐 Bilingual UI friendly | Screenshots verify both English and Chinese UI |

<a name="en-design"></a>

## 🎨 Theme Design

### Palette Philosophy

A two-layer scheme: low-saturation background, high-legibility accents. Backgrounds stay inside the `#141619`–`#2A2D32` cool-gray band and step aside for your content; accent colors appear only when something is **selected, active, or flagged**. The UI never competes for attention, yet what matters always pops.

### Core Palette

| Hex | Usage | Description |
| --- | --- | --- |
| `#141619` | 3D viewport gradient base | Deepest cool gray — the viewport's night sky |
| `#17191C` / `#1C1E22` | Panel & editor backgrounds | Main background layers |
| `#23262B` / `#2C3035` | Panel back / header | Subtle elevation between panel body and header |
| `#2A2D32` | Widget base | The "stone surface" of buttons and fields |
| `#35D6E8` | Primary accent / selection / slider | The ice-cyan heart of the theme |
| `#2A8A9C` | Widget selected state | A deeper cyan for pressed states |
| `#5FE6F2` / `#7FEEFF` | Vertex select / active object | Brightest cyans for the most active elements |
| `#F26D7D` | X axis / autokey / error | Coral |
| `#6FE39A` | Y axis / gizmo / after current frame | Mint |
| `#6FA8FF` | Z axis | Sky blue |
| `#FFB84D` | Selected edge / face dot / emphasis | Amber |
| `#E3E8ED` / `#F4F8FB` | Body / highlight text | Cool whites, easy on the eyes |
| `#5C6B78` | Node grid color | The color of the lines on your node canvas |

<a name="en-addon"></a>

## 🔲 Node Grid Add-on

Named **Liquid Glass · Node Grid Lines**, the add-on targets Blender 4.5 and up. It does exactly one thing: replace the fiddly dot backdrop of node editors with clean, rule-straight grid lines.

The lines follow your theme's color, so switching themes recolors the grid too. As you zoom, lines fade in and out just like the native dots — no abrupt popping. Enabling and disabling it is clean, with no leftover settings in Blender.

In Shading, Geometry Nodes, and Compositing, it lets nodes and wires float on a sheet of graph paper, making connections easier to read along the grid.

<a name="en-install"></a>

## 🚀 Installation

### ① Install the Theme

1. Open `Edit › Preferences…` (`Blender › Preferences…` on macOS).
2. Pick **Themes** on the left, then click **Install…** at the top right.
3. Choose `Slate&Teal4.5.xml`.
4. Select **Liquid Glass Dark** from the dropdown. If a `.001` suffix appears, choose the newest one.
5. Changes apply instantly — no restart needed.

> ✅ **Verify:** Cool-gray viewport, ice-cyan selection outline, no orange in the outliner.

### ② Install the Node Grid Add-on

1. `Edit › Preferences… › Add-ons`, then click **Install from Disk…** (labelled **Install…** in some 4.x builds).
2. Choose `Slate&Teal_node_grid.py`.
3. Enable **Liquid Glass · Node Grid Lines** in the add-on list.
4. Open any node editor (Shading / Geometry Nodes / Compositing) — dots become a grid.

> 💡 The add-on modifies no Blender system files; disabling it restores everything.

<a name="en-usage"></a>

## 🎮 Usage

| Scenario | Description |
| --- | --- |
| Colors only | Install only the theme — three minutes, done |
| Grid only | Install only the add-on — works under any theme |
| Full experience | Install both; theme first, then add-on |
| Restore default | Disable the add-on; switch back to a default theme |

**Works in:** Shader Nodes, Geometry Nodes, Compositing, and other node-based editors.

<a name="en-faq"></a>

## ❓ FAQ

<details>
<summary><b>Can I use the 4.5 theme in Blender 5.x?</b></summary>

This repo ships the 4.5 theme only. Blender 5.x uses a different theme structure, so some colors will not apply from a 4.5 file. **Use a 5.x-specific theme file** (not included here).
</details>

<details>
<summary><b>Why is my node editor still dotted after installing the theme?</b></summary>

The theme only handles colors. For grid lines, install `Slate&Teal_node_grid.py` separately.
</details>

<details>
<summary><b>Enabled the add-on but nothing changed?</b></summary>

Make sure you're in a node editor (Shading / Geometry Nodes / Compositing) — grids won't appear in a plain 3D viewport. If still missing, switch workspaces, or restart Blender.
</details>

<a name="en-credits"></a>

## 🙏 Credits & License

Made by **[ArtNh](https://github.com/ArtNh)** for Blender 4.5. Screenshots captured in Blender 4.5.16 LTS (both English and Chinese UI). No open-source license is declared yet — please contact the author before commercial use or redistribution.

---

<div align="center">

**If this palette made your Blender a little quieter, it has done its job.**

<a href="#chinese"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-%E5%88%87%E6%8D%A2%E8%AF%AD%E8%A8%80-35D6E8?style=for-the-badge" alt="切换到中文"></a>

⭐ [Star](https://github.com/ArtNh/SlateTeal_BlenderTheme) · 🐛 [Issue](https://github.com/ArtNh/SlateTeal_BlenderTheme/issues) · 💬 [Feedback](https://github.com/ArtNh/SlateTeal_BlenderTheme/issues/new)

</div>
