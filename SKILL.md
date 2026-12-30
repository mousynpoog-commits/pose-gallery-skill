---
name: pose-gallery
description: AI 姿势/服装/角色参考库（ai-pose-gallery.anhao.app，MCP 免密钥）。用户要写真、换装、换姿势、角色设定卡、挑服装/发型参考时使用：先检索参考图，再拼提示词出图。
---

# Pose Gallery 参考库

远程 MCP：https://ai-pose-gallery.anhao.app/mcp（免账号免密钥，SFW 默认开）
本地客户端：`python3 ~/workspace/custom-skills/pose-gallery/bin/pose.py <tool> '<json-args>'`

工具：get_gallery_stats、search_characters、search_poses、search_costumes、search_portraits、get_item_detail、compose_character_recipe、build_character_sheet_prompt。中英文查询都支持。

库规模（2026-12-30 实测）：角色卡 1000、姿势 1439、服装 3224、人像发型 1499。

用法：按用户需求检索（服装/姿势/发型/角色卡），拿到 image_url 后下载参考图，传给 media.image_gen 作为参考图生成；或用 compose_character_recipe 拼多图提示词。服装图许可为个人学习/AI 参考，勿商用转售。
