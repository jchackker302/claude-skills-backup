"""Self-learning for the SFX skill. Every correction from Jayson becomes a lesson row AND a gate id.
Usage: python learn.py add "<what went wrong>" "<rule to follow>" "<check to run>"
       python learn.py list
Lessons: logs/lessons.csv (id, date, mistake, rule, check). Gates: logs/gates.json (id -> check text).
sfx_gates.py reads gates.json so every saved rule is enforced on the next run.
"""
import csv, json, os, sys, datetime
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(H, 'logs'); CSV = os.path.join(LOG, 'lessons.csv'); GATES = os.path.join(LOG, 'gates.json')
os.makedirs(LOG, exist_ok=True)
def rows():
    return list(csv.DictReader(open(CSV, encoding='utf8'))) if os.path.exists(CSV) else []
def add(mistake, rule, check):
    r = rows(); lid = 'L%03d' % (len(r) + 1); gid = 'G%03d' % (len(r) + 1)
    new = not os.path.exists(CSV)
    with open(CSV, 'a', newline='', encoding='utf8') as h:
        w = csv.writer(h)
        if new: w.writerow(['id', 'date', 'mistake', 'rule', 'gate'])
        w.writerow([lid, datetime.date.today().isoformat(), mistake, rule, gid])
    g = json.load(open(GATES, encoding='utf8')) if os.path.exists(GATES) else {}
    g[gid] = {'rule': rule, 'check': check, 'lesson': lid}
    json.dump(g, open(GATES, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'{lid} -> {gid}: {rule}')
if __name__ == '__main__':
    if sys.argv[1] == 'add': add(*sys.argv[2:5])
    elif sys.argv[1] == 'list':
        for r in rows(): print(r['id'], r['gate'], r['rule'])
