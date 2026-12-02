# Data build tools

`index.html` Embeds MITRE ATT&CK Enterprise data (techniques, mitigations, technique–mitigation mappings) with the mitigation text updated for current operating systems.

To refresh it when MITRE publishes a new ATT&CK version:

1. Download `enterprise-attack.json` from https://github.com/mitre-attack/attack-stix-data (folder `enterprise-attack/`).
2. Run `python3 gen_data.py enterprise-attack.json data.js` (keep `modernise.py` in the same folder).
3. In `index.html`, replace the block of lines from `const ATTACK_VERSION` down to `const LEGACY_RULES = …;` with the contents of `data.js`.
4. Review the "rules used" count printed by `gen_data.py`. If MITRE has reworded text, some rules in `modernise.py` may no longer match — check the Legacy Updates sheet of a test export.

`modernise.py` Holds the find-and-replace rules that bring legacy OS references (Windows 10, Server 2012, EMET, WSUS, etc.) up to date. Edit `OS_BASELINE` there when your supported operating system baseline changes.
