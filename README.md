# 富春山居（Fuchun Shanju）· Antigravity 中国山水插件

以元代黄公望《富春山居图》为灵感的 **Antigravity** 昼夜双模式中国水墨山水插件——包含完整的 **昼/夜水墨主题与动态壁纸**，以及一个 **可交互赏画侧边栏面板（MCP App）**。

## 视觉预览

| 昼 · 富春晴岚（Light） | 夜 · 富春夜泊（Dark） |
| :---: | :---: |
| ![富春晴岚](./assets/fuchun-scroll-day.jpg) | ![富春夜泊](./assets/fuchun-scroll-night.jpg) |

## 功能亮点

### 1. 昼夜双模式水墨主题与动态壁纸
- **昼 · 富春晴岚（浅色模式）**：熟宣底色（`#F2EFE2`）、松烟墨字、石青松黛主色与朱砂印泥点缀。首页展示披麻皴水墨远山、松下茅亭与一叶渔舟，叠加流云烟岚、江波微动与远空微鹭动效；对话区采用大面积宣纸留白与手卷丝边微饰，保证代码与正文阅读清晰护眼（全套对比度均达 WCAG AA/AAA 标准）。
- **夜 · 富春夜泊（深色模式）**：宿墨夜江底色（`#141817`）、月白字色与渔火暖金主色。首页展示月下远山、玉兰松枝、水阁灯火与独钓渔舟，叠加呼吸灯晕、江面金波与星火微光动效；对话区保留纯净墨色阅读区与页边轻盈萤火。

### 2. 可交互赏画侧边栏面板（MCP App · 富春赏画）
- **手卷展卷与漫游**：支持鼠标拖拽漫游、滚轮定点缩放、底部缩略图跳转，以及依古画传统「从右至左」自动缓行展卷。
- **昼夜与天色意境**：自动同步 Antigravity 宿主明暗主题，也可手动滑动 **昼 ↔ 夜** 过渡条，自由切换 **烟岚 / 烟雨 / 晴空** 与 **渔火** 开关。
- **点墨生灯与朱文钤印**：点击画卷任意位置荡起水墨涟漪，夜色中惊起暖金星火；开启「钤印」可在留白处加盖「富春 / 清欢 / 烟雨 / 隐逸」朱文闲章并自动持久化。
- **四境题跋导览**：点击画卷上的 **松亭远眺、一叶渔舟、层峦烟岚、水村石桥** 标注平滑运镜聚焦，阅览笔法赏析并可一键请 AI 为该景题诗品评。

## 安装方法

直接克隆到 Antigravity 全局插件目录即可（零第三方依赖，仅需系统自带 Python 3）：

```bash
git clone https://github.com/KongBai233/Fuchun-Shanju.git ~/.gemini/config/plugins/fuchun-shanju
```

安装完成后：
1. 在 Antigravity 的 **Customizations / Plugins** 中打开 **富春山居**，在 **Themes** 卡片点击 **Apply**（随时可在 **Settings > Appearance > Preset** 切换）。
2. 在右侧边栏点击 **`+`** 菜单选择 **「富春赏画」**（或从左侧导航栏全屏打开），即可开启互动赏画长卷。

## 目录结构

```text
fuchun-shanju/
├── plugin.json                 # 插件清单
├── mcp_config.json             # MCP App 侧边栏服务配置
├── themes/
│   ├── fuchun-day.json         # 昼 · 富春晴岚（Light）
│   └── fuchun-night.json       # 夜 · 富春夜泊（Dark）
├── assets/                     # 动态 SVG / 高清水墨壁纸、长卷与徽章图标
├── app/
│   └── scroll.html             # 可交互赏画单页应用（SEP-1865 MCP App）
└── bin/
    └── fuchun-scroll-server.py # 零依赖 Python stdio MCP 服务
```
