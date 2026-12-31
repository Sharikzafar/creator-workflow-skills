# Creator Workflow Skills

v0.1 — experimental open-source workflow.

A compact, **offline-first character animation production skill**, with evidence-based asset and review gates for short narrative animation. It is an original, generalized adaptation of an existing animation production workflow. It does not download characters, generate video, claim animation quality, or publish. The included validator checks only structural requirements and evidence hashes — it cannot authenticate approvals or judge artwork.

## Try it locally

Requirements: Python 3.9+ (standard library only). Blender is optional for the read-only rig inventory helper. Work on a trusted local copy of any Blender file. No network or third-party runtime is needed.

```sh
cd skills/character-animation-production
python3 -B -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/preflight.py templates/production-manifest.json --stage art
```

The draft template intentionally exits **2** (BLOCKED). An exit 0 indicates a structurally complete manifest, **not** permission or visual approval.

### Install into a compatible agent

Review the files first. Copy only the `skills/character-animation-production` directory into your agent's configured user skills folder or project skills directory. Do not overwrite existing skills without reviewing them. Agent integrations and folder locations vary by version; see your agent's official instructions. Start by asking it to create a shot plan and run preflight on a draft manifest. The procedure and Python tests were verified locally; no hosted account install is claimed.

For a trusted editable Blender file (optional):

```sh
blender --disable-autoexec -b path/to/scene.blend --python scripts/inspect_rig.py
```

The helper prints a rig inventory; it does not save/render or validate aesthetics.

## Complementary skills

See [upstream index](UPSTREAM.md) for a short collection of useful third-party skills reviewed in an existing local creative workflow. This repository does **not** redistribute them or imply their authors endorse this project.

## What is next?

- Receive independent feedback on the manifest format and failure messages.
- Add more synthetic fixtures for error cases.
- Test the optional rig inspector with a documented, licensed example.
- Collect real issue reports, fix reproducible problems and document actual improvements.

No production-quality claim is made. This repository contains workflow guidance, synthetic templates and validation tools only, not assets or account credentials.

See [contribution guidance](CONTRIBUTING.md). Original materials are licensed under [MIT](LICENSE); linked upstream projects retain their respective licenses.


Developed with AI assistance under the direction of Sharik Zafar. Feedback and reproducible issues are welcome.
