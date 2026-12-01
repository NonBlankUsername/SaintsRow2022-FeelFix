# Saints Row 2022 Feel Fix

Balance and feel patch for Saints Row (2022). Goal: guns that hit harder and cars that have weight, without rewriting the story or shipping Volition's original files.

This repository holds our patch rules, scripts, and notes. It does not contain extracted game archives.

## Status

| | |
|---|---|
| Created | Public repo, scope, install notes, local patch script |
| Completed | Project skeleton and the rules the first patch will apply |
| Unfinished | Real table edits. Needs files extracted from a local PC install |
| Next | Extract weapon and vehicle tables, run `tools/apply_feel.py`, patch with Saints Row Reboot Tools, playtest |

## What this mod will change

In scope for v1:

- Weapon player damage, NPC damage, ragdoll force, and spread so shots feel heavier.
- Vehicle torque, top speed, angular damping, and tire friction so cars feel less floaty.

Out of scope until the file formats are confirmed readable:

- Crew dialogue and story rewrites.
- New missions or a living open world.
- Launch-era bugfixes that official patches already covered.

## What you need

1. A PC copy of Saints Row (2022).
2. [Saints Row Reboot Tools](https://github.com/rgbpanda/SaintsRowRebootTools) (extract + experimental patch).
3. Python 3. No extra packages.

You do not upload game files here. Keep extracts on your machine.

## Install (once tables are extracted)

1. Back up the game, or be ready to verify files in Steam or Epic.
2. Extract the archives that contain weapon and vehicle tables into a folder you own, for example `vanilla/`.
3. Copy that folder. Do not edit the only copy.
4. From this repo:

```bash
python tools/apply_feel.py --input /path/to/vanilla --output /path/to/mod_data
```

5. Put the files from `mod_data` into the game's `sr5/mod_data` folder (names must match the originals).
6. Run Reboot Tools **Patch**. **Unpatch** restores the previous state if `mod_config/patch.json` is intact.
7. If the game breaks, verify files in the launcher.

The script only rewrites numeric tags listed in `config/feel.json`. Unknown files are copied unchanged and reported.

## Tuning

Edit `config/feel.json`. Multipliers are relative to the extracted vanilla numbers. `1.0` means no change. Re-run the script after edits.

## Code map

| Path | Role |
|---|---|
| `config/feel.json` | Multipliers. This is the balance sheet. |
| `tools/apply_feel.py` | Walks extracted text tables and applies those multipliers. |
| `docs/STATUS.md` | Milestone log. |

## Legal

Do not commit `.vpp_pc`, `.str2_pc`, or unmodified extracted game data. Those files belong to their rights holders.
