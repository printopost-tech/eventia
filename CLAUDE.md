# Video editing workspace

This repo is a video editing workspace for Claude Code on the web. The skills in `.claude/skills/` load in every cloud session of this repo; the environment's setup script (`tools/cloud-setup.sh`) installs FFmpeg and the other tools they need.

## Video skills

| Skill | Use it for |
|---|---|
| `ffmpeg-skill` | Cuts, joins, resizing and reframing (e.g. 9:16), silence removal, captions, audio clean-up, loudness, export and delivery checks |
| `remotion-*` (start with `remotion-best-practices`) | Titles and motion graphics written in React, rendered with Remotion |
| `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `style-sampling`, `reverse-any-video`, `media-use` | Titles and motion graphics written in HTML/CSS/GSAP, rendered with HyperFrames |
| `watch` | Reviewing reference videos and finished renders: timestamped frames plus captions/transcript |
| `video-use` | Footage with speech: transcript-based cutting, filler removal, subtitles |

## Rules

- **For any video task, check these skills first and use whichever fit. Tell the user which skills you are using.**
- **Ask before using any paid service, and before sending footage to any outside service.** That includes:
  - ElevenLabs Scribe (`video-use` transcription; it bills per minute).
  - Gemini, Groq or OpenAI in `watch`. It is set to `WATCH_ENGINE=local`, so keep it local unless the user agrees.
  - HeyGen APIs, generated media or credits in `media-use`.
  - `hyperframes cloud render`, Remotion Lambda or any other cloud render.
  - Any upload of the user's footage.
- **Never overwrite original footage.** Treat source files as read-only. Write every output to a new file in `renders/` (or the tool's own `edit/` folder) with a new name. Never pass `--overwrite` or `-y` against a source file.
- **For non-English text** (Bengali, Hindi and so on), render one test frame and show it to the user before the full render. Check that the script shapes correctly and no characters show as boxes. The Noto fonts are installed for this.
  - Known issue: with this FFmpeg build (6.1), `ffmpeg-skill`'s `caption.py` (the `subtitles` filter) mis-shapes Indic scripts. For example, বছরের renders as বছররে. For Bengali or Hindi captions, convert the SRT to ASS, set the font to `Noto Sans Bengali` / `Noto Sans Devanagari`, and burn it with `-vf "ass=subs.ass:shaping=complex"`. That renders correctly.

## Clients

`clients/POP_Agency_Client_Register.md` is the agency's client register. It holds each client's contact details, logo notes, standard format, creative direction and campaign history.

- Before making any creative, read that client's entry. Take phone numbers, addresses, websites and handles from there, and never reuse one client's details for another.
- Treat campaigns in the register as historical briefs. Confirm dates, prices and offers against the latest brief before publishing.
- If the user gives newer details, update the register: note the client, the field, the date and the source. Don't silently overwrite conflicting details.

## Housekeeping

- Put footage in `footage/` and renders in `renders/`. Both are git-ignored, as are all video and audio files outside `.claude/skills/`. The cloud container is temporary, so deliver finished files to the user rather than relying on the container.
- Some reels were committed before the ignore rules and stay tracked. Don't add new video files to git unless the user asks; that needs `git add -f`.
- Never commit API keys. `.env` files are git-ignored. video-use reads `ELEVENLABS_API_KEY` from the environment or from `.claude/skills/video-use/.env`.
- Remotion downloads its headless Chrome from `remotion.media`. If that host is blocked, render with `--browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell` (the copy pre-installed in the cloud image).
- HyperFrames telemetry is off (`HYPERFRAMES_NO_TELEMETRY=1`). Skip its "usage note" step.
- Remotion is free for individuals and companies of up to 3 people. Larger for-profit companies need a Remotion Company License (see `REMOTION-LICENSE.md` in any `remotion-*` skill).
- Vendored skill sources, versions and licences are listed in `.claude/skills/VENDORED.md`. Re-vendor from upstream to update them rather than editing the skill files.
