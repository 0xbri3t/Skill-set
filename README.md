<img src="assets/banner.svg" alt="Skill-set" width="100%">

My skills for coding agents, sorted by category. Each skill is a folder
with a `SKILL.md` that your agent reads when a task calls for it.

## Install

Pick from the whole library:

```sh
npx skills add 0xbri3t/Skill-set
```

Or take one skill by name:

```sh
npx skills add 0xbri3t/Skill-set --skill ui-ux-design
```

The installer works with Claude Code, Codex, Cursor and other agents. Add `-g` to have the skill in
every project, and run `npx skills update` to get new versions.

<details>
<summary>Install a whole category as a Claude Code plugin</summary>

Run these inside Claude Code:

```text
/plugin marketplace add 0xbri3t/Skill-set
/plugin install design@0xbri3t
```

</details>

## Design

| Skill | Use it for |
|---|---|
| [ui-ux-design](skills/design/ui-ux-design/SKILL.md) | Designing, building or reviewing websites and web apps so they do not look AI-made. Covers visual polish, motion values, heroes and effects, and a checklist before you publish. |
| [mobile-app-design](skills/design/mobile-app-design/SKILL.md) | Designing, building or reviewing iOS and Android apps that feel native and do not look AI-made. Covers navigation, states, forms, permissions, look and motion, Expo code, and a checklist for both stores. |

## Add a skill

1. Put it in `skills/<category>/<skill-name>/SKILL.md`. The folder name and the `name` field match.
2. Add a row for it to its category table in this README.
3. Add its path to the plugin with the same name as the category in
   [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json).
4. Run `python3 scripts/check.py`. It reports anything missing in steps 1 to 3, broken links and
   local file paths. After `prek install` it also runs before each commit.

## License

[MIT](LICENSE)
