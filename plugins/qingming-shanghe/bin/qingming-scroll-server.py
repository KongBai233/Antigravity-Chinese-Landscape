#!/usr/bin/env python3
"""Zero-dependency stdio MCP App server for the Qingming Shanghetu interactive scroll."""

import argparse
import base64
import json
import os
import sys
from pathlib import Path

APP_URI = "ui://qingming-shanghe/scroll.html"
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
    html = html.replace("__DAY_SCROLL_URI__", get_data_uri("qingming-scroll-day.jpg"))
    html = html.replace("__NIGHT_SCROLL_URI__", get_data_uri("qingming-scroll-night.jpg"))
    return html


def load_state(state_file: Path) -> dict:
    try:
        if state_file.is_file():
            data = json.loads(state_file.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
    except Exception as exc:
        print(f"[qingming-scroll] state load warning: {exc}", file=sys.stderr, flush=True)
    return {"weather": "rain", "inkLevel": 3, "lanterns": True, "seals": []}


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
        "name": "open_qingming_scroll",
        "title": "清明赏画",
        "description": (
            "打开北宋张择端《清明上河图》可交互赏画侧边栏面板，支持虹桥烟雨与汴京上元夜昼夜过渡、"
            "手卷漫游缩放、自动展卷、四重烟火档位条、点墨生灯、自定义朱文钤印与纯本地古琴雅乐。"
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "mode": {
                    "type": "string",
                    "enum": ["day", "night"],
                    "description": "可选：初始昼夜模式（day 虹桥烟雨 / night 汴河灯影）",
                },
                "weather": {
                    "type": "string",
                    "enum": ["clear", "mist", "rain"],
                    "description": "可选：初始天色意境（clear 晴空 / mist 烟岚 / rain 烟雨）",
                },
                "scene": {
                    "type": "string",
                    "enum": ["willow", "bridge", "market", "gate"],
                    "description": "可选：初始聚焦景致（willow 柳岸 / bridge 虹桥 / market 酒楼 / gate 城楼）",
                },
            },
        },
        "_meta": {
            "ui": {"resourceUri": APP_URI},
            "com.google.antigravity/ui": {
                "entrypoints": [
                    {
                        "type": "aux_pane",
                        "title": "清明赏画",
                        "hideFloatingComposer": True,
                    },
                    {
                        "type": "global",
                        "title": "清明赏画",
                    },
                ]
            },
        },
    },
    {
        "name": "save_qingming_state",
        "title": "Save Qingming Scroll State",
        "description": "Persist viewing state (nightMix, weather, inkLevel, lanterns, seals) for the Qingming scroll app.",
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
        "name": "清明上河互动长卷",
        "description": "北宋《清明上河图》昼夜双模式互动赏画侧边栏应用",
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
    if req_id is None:
        return

    try:
        if method == "initialize":
            client_proto = params.get("protocolVersion") or "2025-06-18"
            result = {
                "protocolVersion": client_proto,
                "capabilities": {"tools": {}, "resources": {}},
                "serverInfo": {"name": "qingming-shanghe-scroll", "version": "1.0.0"},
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
            result = {
                "contents": [
                    {
                        "uri": APP_URI,
                        "mimeType": "text/html;profile=mcp-app",
                        "text": render_app_html(),
                        "_meta": {"ui": {"prefersBorder": False}},
                    }
                ]
            }
        elif method == "tools/call":
            name = params.get("name")
            args = params.get("arguments") or {}
            if name == "open_qingming_scroll":
                merged = load_state(state_file)
                if args.get("mode") in ("day", "night"):
                    merged["mode"] = args["mode"]
                    merged["nightMix"] = 0.0 if args["mode"] == "day" else 1.0
                if args.get("weather") in ("clear", "mist", "rain"):
                    merged["weather"] = args["weather"]
                if args.get("scene") in ("willow", "bridge", "market", "gate"):
                    merged["scene"] = args["scene"]
                result = {
                    "content": [
                        {
                            "type": "text",
                            "text": (
                                "已打开《清明上河图》互动赏画长卷。支持拖拽漫游、滚轮缩放、"
                                "自动展卷、虹桥烟雨与汴京上元夜昼夜无缝过渡、四重烟火档位条、自定义钤印与古琴雅乐。"
                            ),
                        }
                    ],
                    "structuredContent": merged,
                }
            elif name == "save_qingming_state":
                saved = save_state(state_file, args)
                result = {
                    "content": [{"type": "text", "text": "已保存清明上河赏画偏好。"}],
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
        print(f"[qingming-scroll] error handling {method}: {exc}", file=sys.stderr, flush=True)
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
            print(f"[qingming-scroll] bad json: {exc}", file=sys.stderr, flush=True)
            continue
        if isinstance(req, dict):
            handle_request(req, state_file)


if __name__ == "__main__":
    main()
