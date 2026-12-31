---
name: character-animation-production
description: Produce original stylized 3D character-led narrative shorts with reusable rigs, voice-timed acting, Blender Python or local code, shot staging and evidence-based preview gates. Use for recurring human 3D characters, animated dialogue, expressions, physical interactions and narrative shorts; not product-only CG, static illustrations or generic motion graphics.
---
# Character Animation Production

A reusable character kit, not a fresh generation per shot, is the production unit. Work in the selected project; retrieve its latest creative direction, actual references, previous rejected frames, approved character/wardrobe and assets. If absent, say so and keep the proposal provisional. Never call a rejected test approved. The engine is a tool, not a style.

## Route and stop rules
- Use Blender Python with existing verified local Blender for sculpted/rigged humans and editable .blend; use local Three.js only when a suitable mesh/skin/shape-key pipeline and shot renderer already exist. Avoid primitive sphere/box assembly, rigid limbs, camera-only motion, and photoreal substitute footage. Do not introduce an online generator merely to rescue art quality.
- Reuse a licensed original mesh/rig or create a new one with intentional proportions, topology, face/hand controls; record asset origin, license, version and usage. An example library rig is a starting point, not an original character. No creator's identifiable character, clip, or music copied.
- Default to local, non-metered work. Each provider use, including free metered quota, needs separate explicit approval of provider, quantity, cap, and task. No publication, new permission or purchase. A request for a preview is not approval of the full film.
- Read [production workflow](references/production.md), [acting and camera](references/acting.md), and the applicable project profile. Use a project-owned profile stored separately; keep client and story details out of shared skill files.
- Shared asset identity is immutable by version; if a hair/face/clothing/rig change is needed, issue a new version and re-review. Save the editable source and measured QC, not just an MP4.

## Gates
1. Research → original story → authenticity review (when applicable) → owner-approved story or explicit draft scope. Pitch hooks and turn before investing.
2. Character kit: turnaround, expression sheet, garment & palette, body/face/hand rig, sample contact poses; visually compare with stored references at phone size. Share stills first, owner approval required for reuse in production.
3. Audition actual voice samples under permitted license and quota. Approve diction/acting; lock actual timecoded dialogue, breaths and timing before animating dialogue. No assumed timing from draft text.
4. Storyboard and acting table with every character's response, prop state, camera, shot purpose. Block in rough poses and test a short close-up and contact shot before expensive render. Preview only within owner scope.
5. Review motions at playback speed and contact sheet, voice and sound separately; fix specific failures first. Do not render all shots until character, voice, and motion gates actually pass and owner authorizes full production.
6. Render in short local batches; link editable scene and original/licensed audio; compose, verify decoded audio/video, captions safe area, muted comprehension and native pronunciation. Independent review of actual outputs, not self-reported scores. Owner approval to publish is separate.

## Operational verification
Use [templates/production-manifest.json](templates/production-manifest.json) and [templates/acting-table.csv](templates/acting-table.csv) as working files in the episode folder. Change their status only with real evidence. `python3 scripts/preflight.py MANIFEST --stage {art,motion,final,publish}` is a fail-closed structural/evidence check: it never launches a renderer, authenticates owner approval, contacts a provider or posts. Review approvals in the actual owner-approved conversation or review system; a local JSON cannot create permission. Run on a draft to identify blockers; an exit code 2 means STOP at that stage. The test suite uses synthetic fixtures only. For an existing .blend, run the optional local read-only `blender --disable-autoexec -b FILE --python scripts/inspect_rig.py` to list actual rig/shape-key/action data; structural pass is not visual approval. No downloads or generation are triggered by this skill.
