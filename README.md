# 中国传世山水 · Antigravity 插件合集

一套以中国传世名画为灵感的 **Antigravity** 昼夜双模式主题与可交互赏画侧边栏（MCP App）插件合集。零第三方依赖，仅需系统自带 Python 3，安装即可在设置中自由切换不同朝代与设色流派的画境。

目前已完整收录 **三套传世名画独立插件**（可一键全装、自由切换，互不冲突）：

| 插件 | 目录 | 灵感名作 | 昼（Light）意境 | 夜（Dark）意境 | 侧边栏互动面板 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **富春山居** | [`plugins/fuchun-shanju`](./plugins/fuchun-shanju) | 元 · 黄公望《富春山居图》 | **富春晴岚**：熟宣淡墨、石青松黛、古茶宣花笺气泡 | **富春夜泊**：宿墨夜江、玉兰松枝、孤舟渔火与星火微光 | **富春赏画** |
| **千里江山** | [`plugins/qianli-jiangshan`](./plugins/qianli-jiangshan) | 北宋 · 王希孟《千里江山图》 | **青绿晴岚**：古宋绢、石青石绿重彩、赭石朱砂、宋绢淡金气泡 | **靛青星河**：靛青夜幕、泥金描峰、长桥连灯与金箔星尘 | **千里赏画** |
| **清明上河** | [`plugins/qingming-shanghe`](./plugins/qingming-shanghe) | 北宋 · 张择端《清明上河图》 | **虹桥烟雨**：宣纸垂柳、汴水虹桥、油纸伞纸鸢、汴京古宣气泡 | **汴河灯影**：炭墨夜色、白玉兰影、上元虹桥灯海与升空星火 | **清明赏画** |

---

## 画卷视觉预览

### 一、《富春山居图》· 水墨浅绛（元 · 黄公望）

| 昼 · 富春晴岚（Light） | 夜 · 富春夜泊（Dark） |
| :---: | :---: |
| ![富春晴岚](./plugins/fuchun-shanju/assets/fuchun-scroll-day.jpg) | ![富春夜泊](./plugins/fuchun-shanju/assets/fuchun-scroll-night.jpg) |

### 二、《千里江山图》· 大青绿重彩（北宋 · 王希孟）

| 昼 · 青绿晴岚（Light） | 夜 · 靛青星河（Dark） |
| :---: | :---: |
| ![青绿晴岚](./plugins/qianli-jiangshan/assets/qianli-scroll-day.jpg) | ![靛青星河](./plugins/qianli-jiangshan/assets/qianli-scroll-night.jpg) |

### 三、《清明上河图》· 界画烟雨（北宋 · 张择端）

| 昼 · 虹桥烟雨（Light） | 夜 · 汴河灯影（Dark） |
| :---: | :---: |
| ![虹桥烟雨](./plugins/qingming-shanghe/assets/qingming-scroll-day.jpg) | ![汴河灯影](./plugins/qingming-shanghe/assets/qingming-scroll-night.jpg) |

---

## 共有的核心体验

### 1. 昼夜双模式古韵主题与动态壁纸
- **Home 首页动态画境**：高精度国画质感叠加纯 CSS `@keyframes` 柔和动效（流云烟岚、飞瀑流雾、虹桥灯海、江波微动与星火微光，原生支持 `prefers-reduced-motion`）。
- **Chat 对话区大面积留白 + 输入栏上沿「仿挂件」近景**：中央 75%+ 纯净留白保证长文与代码阅读清晰护眼（全套配色满足 WCAG AA/AAA 标准）；对话气泡采用**半透明古宣/宋绢花笺**与古褐/描金栏线，输入栏上沿精准锚定不拉伸的动态山水/虹桥近景（垂柳、长桥、虹桥、纸鸢、孤舟与升腾星火）。

### 2. 可交互赏画侧边栏面板（MCP App）
- **手卷展卷漫游**：支持鼠标拖拽平移、滚轮定点缩放、底部缩略长卷导航，以及依古画传统「从右至左」自动缓行展卷。
- **昼夜无缝滑块与天色意境**：自动同步宿主明暗主题，也可手动平滑过渡昼夜，自由切换 **烟岚 / 烟雨 / 晴空** 与 **渔火/灯影**。
- **国风动态档位条**：《富春山居》提供 `轻墨 / 淡墨 / 浓墨 / 泼墨`、《千里江山》提供 `石绿 / 石青 / 泥金 / 丹青`、《清明上河》提供 `微雨 / 烟岚 / 市声 / 上元` 四重流动动态条，实时联动烟雨与星火浓度。
- **点墨生灯与自定义朱文钤印**：点击画卷任意处荡起水墨涟漪并在夜色中惊起星火；支持预设印章及任意 **1–4 字自定义印文** 刻章落款并自动持久化。
- **四境题跋导览与 AI 联动**：点击画卷四处标志景致平滑运镜聚焦、阅览笔法赏析，并可一键请 AI 为该景题诗品评。
- **纯本地合成「雅乐」音效**：基于 Web Audio API 零外链实时合成江南烟雨、山谷微风与五声音阶古琴泛音。

---

## 快速安装

### 一键安装全部三套插件（推荐）

```bash
git clone https://github.com/KongBai233/Antigravity-Chinese-Landscape.git
cd Antigravity-Chinese-Landscape
./install.sh
```

### 仅安装其中一套

```bash
# 仅安装《富春山居图》
./install.sh fuchun-shanju

# 仅安装《千里江山图》
./install.sh qianli-jiangshan

# 仅安装《清明上河图》
./install.sh qingming-shanghe
```

安装完成后：
1. 在 Antigravity 的 **Customizations / Plugins** 中打开 **富春山居**、**千里江山** 或 **清明上河**，在 **Themes** 卡片点击 **Apply**（随时可在 **Settings > Appearance > Preset** 中在三套主题与 `Default` 间一键切换）。
2. 在右侧边栏点击 **`+`** 菜单选择 **「富春赏画」**、**「千里赏画」** 或 **「清明赏画」**（也可从左侧主导航栏全屏打开），即可开启互动长卷。

---

## 仓库结构

```text
Antigravity-Chinese-Landscape/
├── README.md                              # 合集说明与三卷视觉预览
├── install.sh                             # 一键安装脚本（支持全装或单装）
└── plugins/
    ├── fuchun-shanju/                     # 《富春山居图》插件（主题 + 富春赏画 MCP App）
    ├── qianli-jiangshan/                  # 《千里江山图》插件（主题 + 千里赏画 MCP App）
    └── qingming-shanghe/                  # 《清明上河图》插件（主题 + 清明赏画 MCP App）
```
