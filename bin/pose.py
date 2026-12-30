#!/usr/bin/env python3
"""AI Pose Gallery MCP client (no auth). Usage: pose.py <tool> '<json-args>' | pose.py tools"""
import json, sys, urllib.request

URL = "https://ai-pose-gallery.anhao.app/mcp"
def rpc(method, params, id=1):
    req = urllib.request.Request(URL, data=json.dumps(
        {"jsonrpc":"2.0","id":id,"method":method,"params":params}).encode(),
        headers={"Content-Type":"application/json","Accept":"application/json, text/event-stream","User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}, method="POST")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())

if __name__ == "__main__":
    if sys.argv[1] == "tools":
        print(json.dumps(rpc("tools/list", {})["result"]["tools"], ensure_ascii=False)[:6000])
    else:
        args = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
        res = rpc("tools/call", {"name": sys.argv[1], "arguments": args})
        print(json.dumps(res, ensure_ascii=False)[:8000])
