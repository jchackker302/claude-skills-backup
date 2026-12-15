"""cc_fetch — the sound director's crate digger. Finds LEGAL free audio online and keeps a local library + licences.
Sources (in order): your own folders (e.g. tracks you downloaded with a paid Epidemic/Artlist account),
Freesound (needs a free API key in env FREESOUND_API_KEY), Openverse (no key; Freesound/Jamendo/ccMixter/Wikimedia).
Only licences that allow commercial use + editing are accepted: CC0, CC-BY (credit written to credits.txt).
Never: NC / ND licences, or previews of paid libraries (e.g. Epidemic Sound previews are NOT licensed for publishing)."""
import json, os, re, shutil, subprocess as sp, time, hashlib, urllib.parse, urllib.request
import numpy as np

UA = 'cinecut/1.0 (video assembly tool; contact: local user)'
LIB = os.path.join(os.path.expanduser('~'), '.cache', 'cinecut', 'library')
OK_LIC = ('cc0', 'by', 'pdm')           # public domain / attribution only
USER_DIRS = [os.path.join(os.path.expanduser('~'), 'cinecut', 'music'), os.path.join(os.path.expanduser('~'), 'cinecut', 'sfx')]

# what a sound director asks for, per job
QUERIES = {
    'whoosh': ['whoosh transition', 'swoosh cinematic', 'whoosh fast'],
    'riser': ['riser cinematic', 'tension riser', 'uplifter'],
    'hit': ['cinematic impact', 'trailer hit', 'impact boom'],
    'boom': ['sub drop', 'cinematic boom', 'deep impact'],
}
DUR = {'whoosh': (.3, 2.5), 'riser': (1.5, 8), 'hit': (.3, 4), 'boom': (.8, 6), 'ambience': (20, 600), 'music': (45, 600)}

def _get(url, timeout=20, headers=None):
    req = urllib.request.Request(url, headers=dict({'User-Agent': UA}, **(headers or {})))
    with urllib.request.urlopen(req, timeout=timeout) as r: return r.read()

def _index():
    p = os.path.join(LIB, 'index.json')
    try: return json.load(open(p, encoding='utf-8'))
    except Exception: return []

def _save_index(ix):
    os.makedirs(LIB, exist_ok=True); p = os.path.join(LIB, 'index.json'); t = p + '.tmp'
    json.dump(ix, open(t, 'w', encoding='utf-8'), indent=1); os.replace(t, p)

def _lic_ok(lic):
    """CC0 / public domain / CC BY only. BY-SA, NC and ND are rejected (share-alike would bind the whole video)."""
    return (lic or '').lower().strip() in OK_LIC

# ---------- providers ----------
def search_openverse(q, kind, n=20):
    cat = 'music' if kind == 'music' else 'sound_effect' if kind != 'ambience' else ''
    params = dict(q=q, license='cc0,by,pdm', page_size=n, mature='false')
    if cat: params['category'] = cat
    data = json.loads(_get('https://api.openverse.org/v1/audio/?' + urllib.parse.urlencode(params)))
    out = []
    for r in data.get('results', []):
        if not _lic_ok(r.get('license')) or not r.get('url'): continue
        out.append(dict(src='openverse', id=r['id'], title=r.get('title') or q, url=r['url'], license=r.get('license'),
                        license_version=r.get('license_version'), creator=r.get('creator') or 'unknown',
                        page=r.get('foreign_landing_url') or '', dur=(r.get('duration') or 0) / 1000, attribution=r.get('attribution') or ''))
    return out

def search_freesound(q, kind, n=20):
    key = os.environ.get('FREESOUND_API_KEY')
    if not key: return []
    lo, hi = DUR[kind]
    params = dict(query=q, filter=f'license:("Creative Commons 0" OR "Attribution") duration:[{lo} TO {hi}]', page_size=n,
                  fields='id,name,previews,license,username,duration,url,avg_rating', sort='rating_desc', token=key)
    data = json.loads(_get('https://freesound.org/apiv2/search/text/?' + urllib.parse.urlencode(params)))
    out = []
    for r in data.get('results', []):
        lic = 'cc0' if 'publicdomain/zero' in r.get('license', '') else 'by' if '/by/' in r.get('license', '') else 'x'
        if lic == 'x': continue
        out.append(dict(src='freesound', id=str(r['id']), title=r['name'], url=r['previews']['preview-hq-mp3'] + f'?token={key}',
                        license=lic, license_version='', creator=r.get('username', ''), page=r.get('url', ''), dur=r.get('duration', 0),
                        attribution=f'"{r["name"]}" by {r.get("username")} (freesound.org) {"CC0" if lic == "cc0" else "CC BY"}'))
    return out

PROVIDERS = [search_freesound, search_openverse]

# ---------- download + clean ----------
def _clean(src, dst, kind):
    """to 48k stereo wav, trim leading silence, peak -1 dBFS. Music/ambience: loudness ~ -18 LUFS so levels are predictable."""
    af = 'silenceremove=start_periods=1:start_threshold=-50dB' if kind in QUERIES else 'anull'
    af += ',loudnorm=I=-18:TP=-1.5:LRA=11' if kind in ('music', 'ambience') else ',dynaudnorm=p=0.89:m=1'
    sp.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vn', '-ac', '2', '-ar', '48000', '-af', af, '-c:a', 'pcm_s16le', dst], check=True,
           stdout=sp.DEVNULL, stderr=sp.PIPE, timeout=300)

def _dur(p):
    try: return float(sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], stdout=sp.PIPE, timeout=30).stdout or 0)
    except Exception: return 0.

def fetch(kind, query, want=3, log=print, offline=False):
    """returns local wav paths (from the library if already collected; downloads new ones when online)."""
    ix = _index(); lo, hi = DUR[kind]
    have = [e for e in ix if e['kind'] == kind and (kind in QUERIES or _match(e, query)) and os.path.exists(e['file'])]
    if len(have) >= want or offline: return have[:want]          # offline: whatever we collected before
    qs = QUERIES.get(kind, [query]) if kind in QUERIES else [query, ' '.join(query.split()[:2])]
    found, seen = [], {e['kind'] + e['src'] + e['id'] for e in ix}
    for q in qs:
        for prov in PROVIDERS:
            try: res = prov(q, kind)
            except Exception as e:
                log(f'SOUND WARN {prov.__name__.split("_")[1]} unreachable ({str(e)[:60]})'); continue
            for r in res:
                if kind + r['src'] + r['id'] in seen or not (lo <= (r['dur'] or lo) <= hi): continue
                seen.add(kind + r['src'] + r['id'])
                d = os.path.join(LIB, kind); os.makedirs(d, exist_ok=True)
                base = os.path.join(d, f"{r['src']}_{re.sub(r'[^A-Za-z0-9]+', '_', r['id'])[:40]}")
                raw = base + '.src'
                try:
                    open(raw, 'wb').write(_get(r['url'], timeout=60)); _clean(raw, base + '.wav', kind)
                except Exception as e:
                    log(f'SOUND WARN skip {r["title"][:30]}: {str(e)[:60]}'); continue
                finally:
                    if os.path.exists(raw): os.remove(raw)
                dur = _dur(base + '.wav')
                if not (lo * .8 <= dur <= hi * 1.2): os.remove(base + '.wav'); continue
                e = dict(r, kind=kind, query=query, file=base + '.wav', dur=dur, got=time.strftime('%Y-%m-%d'))
                e.pop('url', None); ix.append(e); found.append(e); _save_index(ix)
                if len(have) + len(found) >= want: return have + found
            if len(have) + len(found) >= want: break
    return have + found

def _match(e, query):
    w = set(re.findall(r'[a-z]+', query.lower())); t = set(re.findall(r'[a-z]+', (e.get('query', '') + ' ' + e.get('title', '')).lower()))
    return len(w & t) >= max(1, len(w) // 2)

def user_music(asset_dir):
    """tracks the user owns (Epidemic/Artlist downloads, YouTube Audio Library, etc.) — always preferred."""
    dirs = [os.path.join(asset_dir, 'music')] + USER_DIRS[:1]
    return sorted(os.path.join(d, f) for d in dirs if os.path.isdir(d) for f in os.listdir(d)
                  if f.lower().endswith(('.mp3', '.wav', '.m4a', '.aac', '.flac', '.ogg')))

def pick_music(cands, mood, total, analyze):
    """choose the track whose name/tags fit the mood, whose length fits, and whose energy rises (a story, not a loop)."""
    words = set(re.findall(r'[a-z]+', (mood or '').lower()))
    best, bs = None, -9
    for c in cands:
        f = c if isinstance(c, str) else c['file']
        name = os.path.basename(f).lower() + ' ' + ('' if isinstance(c, str) else (c.get('title', '') + ' ' + c.get('query', '')).lower())
        try: bt, en, bpm, mlen = analyze(f)
        except Exception: continue
        s = 1.5 * len(words & set(re.findall(r'[a-z]+', name)))
        s += 1 if mlen >= total else -1 + mlen / max(total, 1)
        s += float(np.clip(en[len(en) // 2:].mean() - en[:len(en) // 3].mean(), 0, .5)) * 2   # builds over time
        if s > bs: best, bs = (f, (bt, en, bpm, mlen)), s
    return best

def credits(path, used):
    lines = []
    for e in used:
        if not isinstance(e, dict): continue
        lic = (e.get('license') or '').upper()
        if lic in ('CC0', 'PDM'): lines.append(f"{e.get('title')} — {e.get('creator')} ({lic}, no attribution required) {e.get('page', '')}")
        else: lines.append(e.get('attribution') or f"\"{e.get('title')}\" by {e.get('creator')}, CC BY {e.get('license_version', '')} {e.get('page', '')}")
    if lines:
        open(path, 'w', encoding='utf-8').write('Audio credits (paste CC BY lines into the post caption/description):\n' + '\n'.join(lines) + '\n')
    return path if lines else None
