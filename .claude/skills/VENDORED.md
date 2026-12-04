# Vendored video skills

Claude Code on the web loads skills from this folder. Repo-declared plugin marketplaces (`extraKnownMarketplaces` / `enabledPlugins`) are not installed in Anthropic-hosted cloud sessions, so the HyperFrames and /watch plugins are vendored here as plain skills.

| Skill folder(s) | Source | Version / commit | Installed with | Licence |
|---|---|---|---|---|
| `ffmpeg-skill` | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | npm 4.40.6 | `npx ffmpeg-skill@4.40.6 --project` | MIT (`ffmpeg-skill/LICENSE`) |
| `remotion-*` (14) | [remotion-dev/skills](https://github.com/remotion-dev/skills) | `10b5cd0` (skills 4.0.548) | `npx skills add remotion-dev/skills -a claude-code -s '*' --copy` | The skills repo ships no licence file. Remotion itself is under the Remotion License (`REMOTION-LICENSE.md`, copied from remotion-dev/remotion) |
| `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling` | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | `1f814a3` (plugin 0.10.15, the core skill set) | `npx skills add heygen-com/hyperframes -a claude-code -s <core set> --copy` | Apache-2.0 (`LICENSE` in each folder) |
| `watch` | [bradautomates/claude-video](https://github.com/bradautomates/claude-video) | `03ceb42` (plugin 0.3.2) | `npx skills add bradautomates/claude-video -a claude-code -s watch --copy` | MIT (`watch/LICENSE`). The plugin's SessionStart dependency check is not included |
| `video-use` | [browser-use/video-use](https://github.com/browser-use/video-use) | `43cfc56` | Copied: `SKILL.md`, `helpers/`, `skills/`, `pyproject.toml`, `.env.example`, `install.md`, `LICENSE` | MIT (`video-use/LICENSE`) |

`skills-lock.json` (repo root) records the source commit and content hash of each skill installed with `npx skills`. Every vendored folder was diffed against its upstream checkout and matched exactly, apart from the added licence files.

To update a skill, re-run its install command (with `--force`), then re-copy its licence file.
