"""Build the JavaScript data constants embedded in index.html from the MITRE ATT&CK STIX bundle.
Usage: python3 -I gen_data.py <enterprise-attack.json> <out.js>"""
import json, re, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from modernise import modernise, COMPILED, OS_BASELINE

EXCLUDE_M = {'M1055', 'M1056'}  # "Do Not Mitigate" and "Pre-compromise" are not supplier controls

b = json.load(open(sys.argv[1]))
coll = next(o for o in b['objects'] if o['type'] == 'x-mitre-collection')
version = coll.get('x_mitre_version')

def live(o): return not o.get('revoked') and not o.get('x_mitre_deprecated')
def ext(o):
    for r in o.get('external_references', []):
        if r.get('source_name') == 'mitre-attack':
            return r['external_id'], r.get('url')
    return None, None
def clean(s):
    s = re.sub(r'\s*\(Citation:[^)]*\)', '', s or '')
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)
    s = re.sub(r'</?code>', '', s)
    return re.sub(r'[ \t]+', ' ', s).strip()
def tactic_name(p):
    return ' '.join(w.capitalize() for w in p.split('-')).replace('And', 'and')

tech_by_ref, mit_by_ref = {}, {}
for o in b['objects']:
    if not live(o): continue
    if o['type'] == 'attack-pattern':
        i, u = ext(o)
        tech_by_ref[o['id']] = dict(id=i, name=o['name'], url=u, platforms=sorted(o.get('x_mitre_platforms', [])),
                                    tactics=[tactic_name(p['phase_name']) for p in o.get('kill_chain_phases', [])],
                                    sub=o.get('x_mitre_is_subtechnique', False), description=clean(o.get('description', '')))
    elif o['type'] == 'course-of-action':
        i, u = ext(o)
        if i and i.startswith('M') and i not in EXCLUDE_M:
            mit_by_ref[o['id']] = dict(id=i, name=o['name'], url=u, description=o.get('description', ''))

by_id = {t['id']: t for t in tech_by_ref.values()}
rule_examples = {}

def mod(text, where):
    new, hits = modernise(clean(text))
    for ri, orig in hits:
        rule_examples.setdefault(ri, orig)
    return new, sorted({ri for ri, _ in hits}), [o for _, o in hits]

TECHNIQUES = {}
for t in sorted(tech_by_ref.values(), key=lambda t: t['id']):
    full = (by_id[t['id'].split('.')[0]]['name'] + ': ' + t['name']) if t['sub'] else t['name']
    TECHNIQUES[full] = {'id': t['id'], 'description': t['description'], 'tactics': t['tactics'],
                        'url': t['url'], 'platforms': t['platforms']}

MITIGATIONS = {}
for m in sorted(mit_by_ref.values(), key=lambda m: m['id']):
    text, rules, orig = mod(m['description'], m['id'])
    entry = {'name': m['name'], 'url': m['url'], 'description': text}
    if rules: entry['rules'] = rules; entry['original'] = orig
    MITIGATIONS[m['id']] = entry

MAPPINGS = {}  # technique ID -> [[mitigation ID, text, rules?, originals?], ...]
for o in b['objects']:
    if o['type'] == 'relationship' and o['relationship_type'] == 'mitigates' and live(o) \
            and o['source_ref'] in mit_by_ref and o['target_ref'] in tech_by_ref:
        mid, tid = mit_by_ref[o['source_ref']]['id'], tech_by_ref[o['target_ref']]['id']
        text, rules, orig = mod(o.get('description', ''), f'{mid}/{tid}')
        row = [mid, text] + ([rules, orig] if rules else [])
        MAPPINGS.setdefault(tid, []).append(row)
for v in MAPPINGS.values():
    v.sort(key=lambda r: r[0])

LEGACY_RULES = []
for i, (cat, rx, repl, why) in enumerate(COMPILED):
    ex = rule_examples.get(i)
    LEGACY_RULES.append({'category': cat, 'original': ex or '', 'updated': rx.sub(repl, ex) if ex else '', 'reason': why})

with open(sys.argv[2], 'w') as f:
    f.write(f'const ATTACK_VERSION = {json.dumps(version)};\n')
    f.write(f'const OS_BASELINE = {json.dumps(OS_BASELINE)};\n')
    for name, obj in [('TECHNIQUES', TECHNIQUES), ('MITIGATIONS', MITIGATIONS), ('MAPPINGS', MAPPINGS), ('LEGACY_RULES', LEGACY_RULES)]:
        f.write(f'const {name} = ' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('version', version, 'techniques', len(TECHNIQUES), 'mitigations', len(MITIGATIONS),
      'mapped techniques', len(MAPPINGS), 'mappings', sum(len(v) for v in MAPPINGS.values()),
      'rules used', len(rule_examples))
