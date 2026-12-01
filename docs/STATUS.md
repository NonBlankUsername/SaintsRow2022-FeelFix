# Milestone log

## 2026-12-01 — skeleton

### Created / changed

- Repository `SaintsRow2022-FeelFix`.
- `README.md` with scope and install steps.
- `config/feel.json` with the first combat and driving multipliers.
- `tools/apply_feel.py`, a local rewriter for extracted text tables.

### Completed

- Public project home and a patch script that does not need the game installed in this environment.
- Decision: v1 is combat feel and vehicle handling only.

### Unfinished

- No confirmed Saints Row 2022 table names yet. The reboot tools can extract archives, but community docs do not publish a stable weapons/handling schema the way Saints Row 2 does.
- No playtest.

### Next

1. On a PC install, extract archives and find files whose text contains weapon damage or vehicle torque fields.
2. Point `apply_feel.py` at that folder.
3. Drop output into `sr5/mod_data` and patch with Reboot Tools.
4. Adjust `config/feel.json` from playtest notes.

Dialogue, side hustles, and mission structure stay blocked until those files are plain text we can edit safely.
