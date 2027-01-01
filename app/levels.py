"""Registry for the Tarot Trials' deeper levels (v1.25), filled by content21.py (trials 1–6) and content22.py (7–12).

LEVELS[trial_id] = [level, ...] for levels 2–9 (level 1 is the card spread itself):
  {'id': 'tr1_l2', 'trial': 'tr1', 'lv': 2, 'kind': 'universe' | 'edge' | 'variant' | 'sanctum' | 'interview' | 'boss',
   'title', 'scene', 'steps': [...]}  with steps in content16's format (M, MS, O, C).
DEEP[card_id] = one 🔬 deep-dive step, added to that card as its last step (how the technique works inside).
C++ and Java versions of code steps are registered with langkit (step id = '<level id>_s<n>')."""
KINDS = {'universe': '🌌 Parallel Universe', 'edge': '🔥 Edge-case Hell', 'variant': '⚔️ Variant Trial', 'sanctum': '🔬 Inner Sanctum',
         'interview': '💼 Interview Chamber', 'boss': '👹 Final Boss'}
LEVELS, DEEP = {}, {}


def level(trial, lv, kind, title, scene, *steps):
    lid = '%s_l%d' % (trial, lv)
    for i, s in enumerate(steps):
        s['id'] = '%s_s%d' % (lid, i + 1)
    LEVELS.setdefault(trial, []).append({'id': lid, 'trial': trial, 'lv': lv, 'kind': kind, 'title': title, 'scene': scene, 'steps': list(steps)})


def deep(card, step):
    step['id'] = card + '_deep'
    DEEP[card] = step


def ITEMS():
    out = [l for ls in LEVELS.values() for l in ls]
    out += [{'id': c, 'steps': [s]} for c, s in DEEP.items()]
    return out
