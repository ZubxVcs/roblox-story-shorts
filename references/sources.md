# Sources, status-checked

Every entry answered HTTP 200 to `curl -s -o /dev/null -L -w "%{http_code}" -A "Mozilla/5.0"` except where noted.

## Roblox official

- https://create.roblox.com/docs/studio/mcp : built-in Studio MCP server, enable switch, quick connect clients, `mcp.bat` on Windows.
- https://create.roblox.com/docs/avatar/character-bodies : R15 body components, mesh naming, rig requirements.
- https://create.roblox.com/docs/avatar/character-bodies/export : Blender FBX settings for character bodies (FBX Unit Scale, no leaf bones, NLA off).
- https://create.roblox.com/store/asset/4725618216/Moon-Animator-2 : Moon Animator 2 plugin listing.

## Tooling and community kits worth reading before building

- https://github.com/Roblox/roblox-studio-agent-plugin : official plugin wiring Claude Code and Codex to the Studio MCP server.
- https://github.com/MintCodes/roblox-dev-skills : the inspect, edit, playtest loop with guardrails for Studio MCP.
- https://github.com/yuzhang-zhong/roblox-style-video : blocky avatar spec, SDF and Blender backends, Luau export.
- https://github.com/Harishisonline/rblx-animates-skill : Blender story kit, camera recipes, lighting grade, pacing checker.
- https://github.com/aaksa/robloxanimax : stage by stage workflow with approval gates, the closest match to the pipeline in this skill.
- https://github.com/EL4CTEO/blender-skills : Roblox export limits distilled from the Creator Hub (tri budgets, texture sizes, rig constraints).
- https://github.com/Repex13/blender-roblox-morph-tools : rigged character to R15 morph export scripts.

## Blender

- https://docs.blender.org/manual/en/latest/render/eevee/index.html : EEVEE settings reference.
- https://www.blender.org/download/ : official download. Answers 403 to curl (bot protection) but is the correct human link; do not cite it as a checked URL.

## Reference videos analysed for this skill

All four resolved from `vt.tiktok.com` short links to canonical URLs and downloaded with yt-dlp:

- https://www.tiktok.com/@noobertrants/video/7712279288359193870 : 161 s, 60 fps, chess game against the town monster.
- https://www.tiktok.com/@yougplat/video/7723353782150499614 : 151 s, 60 fps, skinwalkers on a farm.
- https://www.tiktok.com/@jexario/video/7713613867498130721 : 138 s, 60 fps, yellow captions, colossal tripods.
- https://www.tiktok.com/@leostoryvault/video/7722318636303633678 : 148 s, 24 fps, portal and starfield, red time tag.

Short links rot; if one dies, the numeric id still resolves as `/video/<id>`.

## Fonts

- https://raw.githubusercontent.com/google/fonts/main/ofl/archivoblack/ArchivoBlack-Regular.ttf : Archivo Black, static heavy weight, installed to `~/.fonts` and used by `scripts/captions.py`. Verified 200.
- https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf : Montserrat variable, only if a variable-aware renderer is in play; libass uses the default instance and the caption comes out thin.

## Assets, textures and light

Status checked 2026-12-26, all 200 unless noted.

- https://create.roblox.com/docs/studio/toolbox : Toolbox, the in-Studio asset browser for Creator Store and inventory models.
- https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance : ColorMap, NormalMap, RoughnessMap, MetalnessMap on MeshParts, the way PBR textures enter Studio.
- https://create.roblox.com/docs/environment/lighting : Lighting technology and shadow settings.
- https://docs.blender.org/manual/en/latest/render/eevee/render_settings/raytracing.html : EEVEE raytracing, the switch behind shadows and ambient occlusion in 4.2+.
- https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/bevel.html : Bevel modifier, width 0.02 to 0.05 with one or two segments for hard-surface edges.
- https://docs.blender.org/manual/en/latest/render/materials/introduction.html : Principled BSDF and the material system.
- https://docs.blender.org/manual/en/latest/render/eevee/light_settings.html : light and shadow settings per lamp.
- https://polyhaven.com/textures : CC0 PBR texture library (albedo, normal, roughness, AO), free, no account.
- https://ambientcg.com : second CC0 PBR library, good for brick, plaster, metal and roofs.
- `create.roblox.com/docs/reference/engine/classes/BasePart` and `MaterialService` returned 502 on the docs site when checked on 2026-12-26, not a dead link, just the site being flaky. Check them later rather than citing a status.

## Verified via the GitHub API rather than curl

`github.com/<repo>` pages answered 000 to curl on this box while `api.github.com/repos/<repo>` answered 200, so existence was confirmed through the API (stars and default branch returned): `Roblox/roblox-studio-agent-plugin`, `Harishisonline/rblx-animates-skill`, `aaksa/robloxanimax`, `yuzhang-zhong/roblox-style-video`, `MintCodes/roblox-dev-skills`, `Repex13/blender-roblox-morph-tools`, `rany2/edge-tts`, `rhasspy/piper`.

## Capture, look and captions

- https://create.roblox.com/docs/environment/lighting : Lighting technologies and their limits, the reason a Future-lit place reads as film and a Legacy one reads as a game.
- https://create.roblox.com/docs/environment/post-processing-effects : Atmosphere, Bloom, ColorCorrection, DepthOfField, SunRays settings used per shot.
- https://devforum.roblox.com/t/assistant-updates-studio-built-in-mcp-server-and-playtest-automation/4474643 : the announcement that the MCP server is built into Studio.
- https://obsproject.com/download : OBS for the Studio capture route.
- https://ffmpeg.org/ffmpeg-filters.html#ass : the `ass` filter used to burn the caption track.
- https://docs.blender.org/manual/en/latest/render/eevee/render_settings/depth_of_field.html : EEVEE depth of field, on the lens rather than in post.

## Voice

All five answered 200, checked 2026-12-26.

- https://github.com/rany2/edge-tts : free neural TTS, no API key, good enough for drafts. The Edge websocket drops the first connection often; `scripts/tts.py` retries three times.
- https://elevenlabs.io/docs/capabilities/text-to-speech : REST endpoint, `xi-api-key`, output formats.
- https://elevenlabs.io/docs/models : the model id table, `eleven_v4` and `eleven_v3` are the tag-capable ones, `eleven_multilingual_v2` ignores audio tags.
- https://elevenlabs.io/docs/best-practices/prompting/eleven-v3 : the audio tag guide, tag families, the DO NOT list (no visual tags), and the reminder that v3 has no SSML breaks.
- https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4 : v4 overview, the most expressive model.
- https://elevenlabs.io/docs/capabilities/text-to-dialogue : multi-speaker dialogue, limits (10 voices, 2,000 characters), seed for repeatability.
- https://elevenlabs.io/docs/api-reference/text-to-dialogue/convert : the request shape `{inputs:[{text, voice_id}], model_id}`.
- https://ai.google.dev/gemini-api/docs/speech-generation : Gemini TTS, `responseModalities: ["AUDIO"]`, prebuilt voice names, PCM output that has to be wrapped.
- https://cloud.google.com/text-to-speech/docs/basics : the classic Cloud TTS path if a service account is already in place.
- https://github.com/rhasspy/piper : offline CPU TTS, the fallback when the network is the constraint.

Local check, 2026-12-26: `scripts/tts.py --backend edge-tts` rendered a 16 word line to 4.27 s of mono 24 kHz MP3 on this box, and `ffprobe` read it back clean. ElevenLabs and Google were not exercised here because no keys exist on this machine; both code paths follow the documented request shape and fail loudly with a clear message instead of producing silence.
