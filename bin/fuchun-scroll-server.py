#!/usr/bin/env python3
"""Zero-dependency stdio MCP App server for the Fuchun Shanju interactive scroll."""

import argparse
import base64
import json
import os
import sys
from pathlib import Path

APP_URI = "ui://fuchun-shanju/scroll.html"
PLUGIN_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = PLUGIN_ROOT / "assets"
APP_HTML_PATH = PLUGIN_ROOT / "app" / "scroll.html"

_IMAGE_CACHE = {}


def get_data_uri(filename: str) -> str:
    if filename not in _IMAGE_CACHE:
        raw = (ASSETS_DIR / filename).read_bytes()
        _IMAGE_CACHE[filename] = "data:image/jpeg;base64," + base64.b64encode(raw).decode("ascii")
    return _IMAGE_CACHE[filename]


def render_app_html() -> str:
    html = APP_HTML_PATH.read_text(encoding="utf-8")
    html = html.replace("__DAY_SCROLL_URI__", get_data_uri("fuchun-scroll-day.jpg"))
    html = html.replace("__NIGHT_SCROLL_URI__", get_data_uri("fuchun-scroll-night.jpg"))
    return html


def load_state(state_file: Path) -> dict:
    try:
        if state_file.is_file():
            data = json.loads(state_file.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
    except Exception as exc:
        print(f"[fuchun-scroll] state load warning: {exc}", file=sys.stderr, flush=True)
    return {"weather": "mist", "inkLevel": 3, "lanterns": True, "seals": []}


def save_state(state_file: Path, payload: dict) -> dict:
    clean = {}
    if isinstance(payload.get("nightMix"), (int, float)):
        clean["nightMix"] = max(0.0, min(1.0, float(payload["nightMix"])))
    if payload.get("weather") in ("clear", "mist", "rain"):
        clean["weather"] = payload["weather"]
    if isinstance(payload.get("inkLevel"), int) and 1 <= payload["inkLevel"] <= 4:
        clean["inkLevel"] = payload["inkLevel"]
    if isinstance(payload.get("lanterns"), bool):
        clean["lanterns"] = payload["lanterns"]
    seals = payload.get("seals")
    if isinstance(seals, list):
        clean_seals = []
        for item in seals[:12]:
            if isinstance(item, dict) and isinstance(item.get("text"), str):
                clean_seals.append({
                    "x": int(item.get("x", 0)),
                    "y": int(item.get("y", 0)),
                    "text": item["text"][:4],
                    "rot": float(item.get("rot", 0.0)),
                })
        clean["seals"] = clean_seals

    state_file.parent.mkdir(parents=True, exist_ok=True)
    tmp = state_file.with_suffix(".tmp")
    tmp.write_text(json.dumps(clean, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, state_file)
    return clean


TOOLS = [
    {
        "name": "open_fuchun_scroll",
        "title": "富春赏画",
        "description": (
            "打开《富春山居图》可交互赏画侧边栏面板，支持手卷拖拽缩放、自动展卷、"
            "昼夜过渡、江南烟雨/烟岚动效、点亮渔火、四境题跋导览与朱文钤印。"
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "mode": {
                    "type": "string",
                    "enum": ["day", "night"],
                    "description": "可选：初始昼夜模式（day 富春晴岚 / night 富春夜泊）",
                },
                "weather": {
                    "type": "string",
                    "enum": ["clear", "mist", "rain"],
                    "description": "可选：初始天色意境（clear 晴空 / mist 烟岚 / rain 烟雨）",
                },
                "scene": {
                    "type": "string",
                    "enum": ["pavilion", "boat", "peaks", "bridge"],
                    "description": "可选：初始聚焦景致（pavilion 松亭 / boat 渔舟 / peaks 群峰 / bridge 石桥）",
                },
            },
        },
        "_meta": {
            "ui": {"resourceUri": APP_URI},
            "com.google.antigravity/ui": {
                "entrypoints": [
                    {
                        "type": "aux_pane",
                        "title": "富春赏画",
                        "hideFloatingComposer": True,
                    },
                    {
                        "type": "global",
                        "title": "富春赏画",
                    },
                ]
            },
        },
    },
    {
        "name": "save_scroll_state",
        "title": "Save Fuchun Scroll State",
        "description": "Persist viewing state (nightMix, weather, lanterns, seals) for the Fuchun scroll app.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "nightMix": {"type": "number"},
                "weather": {"type": "string", "enum": ["clear", "mist", "rain"]},
                "inkLevel": {"type": "integer", "minimum": 1, "maximum": 4},
                "lanterns": {"type": "boolean"},
                "seals": {"type": "array"},
            },
        },
        "_meta": {
            "ui": {"visibility": ["app"]},
        },
    },
]

RESOURCES = [
    {
        "uri": APP_URI,
        "name": "富春山居互动长卷",
        "description": "《富春山居图》昼夜双模式互动赏画侧边栏应用",
        "mimeType": "text/html;profile=mcp-app",
        "_meta": {
            "ui": {"prefersBorder": False},
        },
    }
]


def send_json(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def handle_request(req: dict, state_file: Path) -> None:
    req_id = req.get("id")
    method = req.get("method", "")
    params = req.get("params") or {}

    # Notifications have no id and expect no reply
    if req_id is None:
        return

    try:
        if method == "initialize":
            client_proto = params.get("protocolVersion") or "2025-06-18"
            result = {
                "protocolVersion": client_proto,
                "capabilities": {
                    "tools": {},
                    "resources": {},
                },
                "serverInfo": {
                    "name": "fuchun-shanju-scroll",
                    "version": "1.2.0",
                },
            }
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "resources/list":
            result = {"resources": RESOURCES}
        elif method == "resources/read":
            uri = params.get("uri")
            if uri != APP_URI:
                send_json({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32002, "message": f"Unknown resource URI: {uri}"},
                })
                return
            html = render_app_html()
            result = {
                "contents": [
                    {
                        "uri": APP_URI,
                        "mimeType": "text/html;profile=mcp-app",
                        "text": html,
                        "_meta": {"ui": {"prefersBorder": False}},
                    }
                ]
            }
        elif method == "tools/call":
            name = params.get("name")
            args = params.get("arguments") or {}
            if name == "open_fuchun_scroll":
                merged = load_state(state_file)
                if args.get("mode") in ("day", "night"):
                    merged["mode"] = args["mode"]
                    merged["nightMix"] = 0.0 if args["mode"] == "day" else 1.0
                if args.get("weather") in ("clear", "mist", "rain"):
                    merged["weather"] = args["weather"]
                if args.get("scene") in ("pavilion", "boat", "peaks", "bridge"):
                    merged["scene"] = args["scene"]
                result = {
                    "content": [
                        {
                            "type": "text",
                            "text": (
                                "已打开《富春山居图》互动赏画长卷。支持拖拽漫游、滚轮缩放、"
                                "自动展卷、昼夜无缝过渡、烟雨/烟岚动效、点击点墨生灯与四境题跋赏析。"
                            ),
                        }
                    ],
                    "structuredContent": merged,
                }
            elif name == "save_scroll_state":
                saved = save_state(state_file, args)
                result = {
                    "content": [{"type": "text", "text": "已保存画卷赏画偏好。"}],
                    "structuredContent": saved,
                }
            else:
                send_json({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32601, "message": f"Unknown tool: {name}"},
                })
                return
        else:
            send_json({
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            })
            return

        send_json({"jsonrpc": "2.0", "id": req_id, "result": result})
    except Exception as exc:
        print(f"[fuchun-scroll] error handling {method}: {exc}", file=sys.stderr, flush=True)
        send_json({
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32603, "message": str(exc)},
        })


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", default=str(PLUGIN_ROOT / ".data"))
    args, _ = parser.parse_known_args()
    state_file = Path(args.data_dir) / "scroll_state.json"

    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            print(f"[fuchun-scroll] bad json: {exc}", file=sys.stderr, flush=True)
            continue
        if isinstance(req, dict):
            handle_request(req, state_file)


if __name__ == "__main__":
    main()
