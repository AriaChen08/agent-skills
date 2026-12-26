![Aria Chen · Companion Skills](assets/shelf.svg)

# 陪伴与记录 · Companion Skills

有时想找人听自己说完，有时想回头看看这一周过得怎么样。这里有两个面向中文对话的 Codex 技能，可以单独安装。

[English](README.en.md)　·　[AI 技能索引](catalog.json)　·　[独立下载](https://github.com/AriaChen08/agent-skills/releases/latest)

## 想聊聊心事

[**emotional-companion · 情绪陪伴**](skills/emotional-companion/SKILL.md)

先听你说，再按你的节奏梳理关系中的事实、猜测和感受。需要长期记住的内容，逐条征求你的同意。

> 我一直在猜对方为什么没回消息。先听我说，等我讲完再一起看看哪些是我确定知道的。这次不用保存。

```sh
npx skills add AriaChen08/agent-skills --skill emotional-companion
```

## 想回顾日常状态

[**whole-person-companion · 健康记录与回顾**](skills/whole-person-companion/SKILL.md)

把分散的睡眠、饮食、运动和 Apple Watch 记录整理成日记或周报。可用的数据取决于你提供的内容和客户端授权。

> 帮我按天整理这周的睡眠和运动记录，缺失的地方留空。先给我看表格，再决定要不要保存。

```sh
npx skills add AriaChen08/agent-skills --skill whole-person-companion
```

## 安装与隐私

也可以从[下载页](https://github.com/AriaChen08/agent-skills/releases/latest)选择对应 ZIP，解压后把完整技能目录放进 `~/.agents/skills/`。打开 Codex 新对话，输入 `$emotional-companion` 或 `$whole-person-companion` 即可调用。

两个技能都带有可选的 Python 本地记录工具，记录文件未加密。安装不会自动授权访问健康数据。客户端自身的聊天历史与记忆设置需要单独管理。涉及诊断或治疗，请咨询专业人员。
