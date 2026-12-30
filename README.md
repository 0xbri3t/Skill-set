<img src="assets/banner.svg" alt="Skill-set" width="100%">

My skills for coding agents, sorted by category. Each skill is a folder with a `SKILL.md` that your
agent reads when a task calls for it.

## Install

```sh
npx skills add 0xbri3t/Skill-set -g
```

Choose the skills and the agents you use. It works with Claude Code, Codex, Cursor, Gemini CLI,
GitHub Copilot, OpenCode and many more, and only needs Node.js. `-g` adds the skill to every project.
Leave it out to add it only to the one you are in.

Then open a new session and ask as you normally would. To be sure a skill is used, name it:

```text
Use ui-ux-design to improve the pricing page.
```

| To | Run |
|---|---|
| Install one skill without questions | `npx skills add 0xbri3t/Skill-set --skill ui-ux-design -g -y` |
| Get new versions | `npx skills update -g` |
| Remove a skill | `npx skills remove ui-ux-design -g` |

<details>
<summary>Install as a Claude Code plugin instead</summary>

Run these inside Claude Code. The plugin brings every skill in the category:

```text
/plugin marketplace add 0xbri3t/Skill-set
/plugin install design@0xbri3t
```

</details>

## Design

| Skill | Use it for |
|---|---|
| [ui-ux-design](skills/design/ui-ux-design/SKILL.md) | Designing, building or reviewing websites and web apps so they do not look AI-made. Covers visual polish, motion values, heroes and effects, and a checklist before you publish. Ends with a before and after report you can share. |
| [mobile-app-design](skills/design/mobile-app-design/SKILL.md) | Designing, building or reviewing iOS and Android apps that feel native and do not look AI-made. Covers navigation, states, forms, permissions, look and motion, Expo code, and a checklist for both stores. |

### ui-ux-design, before and after

The same plain page before and after the skill, with the same clicks.

The skill checks its work in a browser and records this kind of comparison for you. For that, your
agent needs a browser it can control, such as Playwright, and `ffmpeg` for the GIFs. Without `ffmpeg`
the report uses still images.

<img src="assets/ui-ux-design-browse.webp" alt="Left, a plain record shop page with no motion. Right, the same page after the skill: an opening, records that slide when sorted, and a sleeve that opens into a detail view." width="100%">

<img src="assets/ui-ux-design-basket.webp" alt="Left, records are added and reserved with no feedback. Right, records fly to the basket, the total rolls, the error appears next to its field and a check confirms the reservation." width="100%">

## Add a skill

1. Put it in `skills/<category>/<skill-name>/SKILL.md`. The folder name and the `name` field match.
2. Start the description with "Use when" and say when the skill applies, not what is in it.
3. Keep `SKILL.md` to the steps and move the detail to `references/`, linked from `SKILL.md`. A
   reference of more than 100 lines opens with a `## Contents` list.
4. Make it stand on its own, with no links outside the skill.
5. Add it to its category table in this README, and to the plugin of the same name in
   [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json).
6. Run `python3 scripts/check.py`. After `prek install` it also runs before each commit.

## License

[MIT](LICENSE)
