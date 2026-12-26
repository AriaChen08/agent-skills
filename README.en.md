![Aria Chen · Companion Skills](assets/shelf.svg)

# Companion Skills for Codex

[中文主页](README.md) · [JSON catalog](catalog.json) · [Individual downloads](https://github.com/AriaChen08/agent-skills/releases/latest)

Two Chinese-language agent skills for everyday conversations. Choose the one that fits your task.

| Skill | Example request |
| --- | --- |
| [Emotional support](skills/emotional-companion/SKILL.md) | Listen first, then help me separate what happened from what I inferred. Please save nothing today. |
| [Health tracking](skills/whole-person-companion/SKILL.md) | Summarize my sleep, meals and workouts for the week. Leave missing entries blank. |

Run either command to install one skill.

```sh
npx skills add AriaChen08/agent-skills --skill emotional-companion
npx skills add AriaChen08/agent-skills --skill whole-person-companion
```

Health integrations depend on host permissions. Both skills include optional Python tools for unencrypted local records. Chat history and platform memory are managed separately. Consult a qualified professional for diagnosis or treatment.

Run tests with `python3 -B -m unittest discover -s tests`.
