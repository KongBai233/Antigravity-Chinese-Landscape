#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_PLUGINS_DIR="${SCRIPT_DIR}/plugins"
TARGET_DIR="${ANTIGRAVITY_PLUGINS_DIR:-${HOME}/.gemini/config/plugins}"

ALL_PLUGINS=(
  "fuchun-shanju"
  "qianli-jiangshan"
  "qingming-shanghe"
  "ruihe-tu"
  "yeyan-tu"
  "xuejing-hanlin"
)

if [ "$#" -eq 0 ]; then
  SELECTED=("${ALL_PLUGINS[@]}")
else
  SELECTED=("$@")
fi

mkdir -p "${TARGET_DIR}"

for plugin in "${SELECTED[@]}"; do
  src="${SRC_PLUGINS_DIR}/${plugin}"
  dst="${TARGET_DIR}/${plugin}"
  if [ ! -d "${src}" ] || [ ! -f "${src}/plugin.json" ]; then
    echo "错误：未找到插件 '${plugin}'（可选：${ALL_PLUGINS[*]}）" >&2
    exit 1
  fi
  rm -rf "${dst}"
  cp -R "${src}" "${dst}"
  find "${dst}/bin" -type f -name "*.py" -exec chmod +x {} + 2>/dev/null || true
  echo "✓ 已安装插件：${plugin} -> ${dst}"
done

echo ""
echo "安装完成！打开 Antigravity："
echo "  1. 在 Customizations / Plugins 中打开任意一套名画插件，点击 Themes 卡片上的 Apply 切换主题；"
echo "  2. 在右侧边栏点击 '+' 菜单选择「富春赏画 / 千里赏画 / 清明赏画 / 瑞鹤赏画 / 夜宴赏画 / 寒林赏画」体验互动长卷。"
