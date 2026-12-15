# LEARNINGS (auto-written by auto-learn-log; newest last; read this BEFORE doing the work)

Kinds: RULE = what Jayson said to always/never do. LESSON = a problem hit and how it was fixed. AVOID = a trap. HOWTO = a working recipe to redo.

### [2026-12-14] RULE: gg auto-learn
- Source: Jayson: make the skill auto learn /gg
- What: gg records every problem, fix and correction to its LEARNINGS.md the same turn

### [2026-12-14] LESSON: GLB import path
- What: Copied r180 GLTFLoader imports ../utils but utils was copied into gltf/; dynamic import failed silently
- Cause: relative import path not checked after copy
- Fix: rewrite to ./utils; check import with dynamic import() in page

### [2026-12-14] LESSON: Electron owns studio server
- What: server.mjs changes need the Motion Studio app restart; studio.js and mcp.mjs changes need page reload and MCP reconnect
- Fix: restart app for server.mjs; studio_open for studio.js; /mcp for mcp.mjs

### [2026-12-14] LESSON: Electron cache hides studio fixes
- Source: Jayson: AI cannot arrange GLBs
- What: After editing studio.js, the app kept the old page code across restarts (Electron Cache, Code Cache, GPUCache in AppData\Roaming\motion-studio-app)
- Cause: app disk cache, not the server
- Fix: stop app, delete Cache/Code Cache/GPUCache, start; then confirm with a function toString() check in studio_run_js
