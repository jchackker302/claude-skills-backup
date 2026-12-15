"""cc_xml — FCP7 XML (xmeml v4): File > Import in Premiere Pro, DaVinci Resolve, Final Cut (via XtoCC).
The timeline references the ORIGINAL camera files with exact in/out points, so you finish the edit in your own app.
V1 = shots | A1-A2 = their natural sound (linked) | A3 = SFX | A4 = narration | A5 = music."""
import os
from urllib.parse import quote
from xml.sax.saxutils import escape

TB = 30

def _url(p):
    p = os.path.abspath(p).replace('\\', '/')
    if not p.startswith('/'): p = '/' + p                      # Windows drive: /L:/MKT DATA/...
    return 'file://localhost' + quote(p, safe='/:')

def _rate(): return f'<rate><timebase>{TB}</timebase><ntsc>FALSE</ntsc></rate>'
def _f(sec): return int(round(sec * TB))

def export(path, name, rw, rh, total, shots, audio_tracks):
    """shots: [dict(file, src_in, dur, seq_in, src_dur, has_audio, label)]
    audio_tracks: {track_name: [dict(file, seq_in, dur, src_in, src_dur, vol)]}"""
    files, fid = {}, [0]
    def file_el(p, src_dur, video, audio, w=0, h=0):
        if p in files: return f'<file id="{files[p]}"/>'
        fid[0] += 1; files[p] = f'file-{fid[0]}'
        m = ''
        if video: m += f'<video><samplecharacteristics><width>{w}</width><height>{h}</height></samplecharacteristics></video>'
        if audio: m += '<audio><samplecharacteristics><depth>16</depth><samplerate>48000</samplerate></samplecharacteristics><channelcount>2</channelcount></audio>'
        return (f'<file id="{files[p]}"><name>{escape(os.path.basename(p))}</name><pathurl>{escape(_url(p))}</pathurl>'
                f'{_rate()}<duration>{_f(src_dur)}</duration><media>{m}</media></file>')
    v, a1, n = [], [], 0
    for s in shots:
        n += 1; st, en = _f(s['seq_in']), _f(s['seq_in'] + s['dur']); i0 = _f(s['src_in']); k = s.get('speed', 1)
        i1 = i0 + int(round((en - st) / k))
        tr = '' if k == 1 else (f'<filter><effect><name>Time Remap</name><effectid>timeremap</effectid><effectcategory>motion</effectcategory>'
                                f'<effecttype>motion</effecttype><mediatype>video</mediatype><parameter><parameterid>speed</parameterid>'
                                f'<name>speed</name><value>{100 / k:.2f}</value></parameter><parameter><parameterid>variablespeed</parameterid>'
                                f'<name>variablespeed</name><value>0</value></parameter></effect></filter>')
        fe = file_el(s['file'], s['src_dur'], True, s['has_audio'], *s.get('wh', (rw, rh)))
        links = (f'<link><linkclipref>v{n}</linkclipref><mediatype>video</mediatype><trackindex>1</trackindex><clipindex>{n}</clipindex></link>'
                 f'<link><linkclipref>a{n}</linkclipref><mediatype>audio</mediatype><trackindex>1</trackindex><clipindex>{len(a1) + 1}</clipindex></link>') if s['has_audio'] and k == 1 else ''
        v.append(f'<clipitem id="v{n}"><name>{escape(s.get("label", os.path.basename(s["file"])))}</name><enabled>TRUE</enabled>'
                 f'<duration>{_f(s["src_dur"])}</duration>{_rate()}<start>{st}</start><end>{en}</end><in>{i0}</in><out>{i1}</out>{fe}{tr}{links}</clipitem>')
        if s['has_audio'] and k == 1:
            a1.append(f'<clipitem id="a{n}"><name>{escape(os.path.basename(s["file"]))}</name><enabled>TRUE</enabled>'
                      f'<duration>{_f(s["src_dur"])}</duration>{_rate()}<start>{st}</start><end>{en}</end><in>{i0}</in><out>{i1}</out>'
                      f'<file id="{files[s["file"]]}"/><sourcetrack><mediatype>audio</mediatype><trackindex>1</trackindex></sourcetrack>'
                      f'<filter><effect><name>Audio Levels</name><effectid>audiolevels</effectid><effectcategory>audiolevels</effectcategory>'
                      f'<effecttype>audiolevels</effecttype><mediatype>audio</mediatype><parameter><parameterid>level</parameterid>'
                      f'<name>Level</name><value>{s.get("vol", .3):.3f}</value></parameter></effect></filter>{links}</clipitem>')
    tracks_a = [''.join(a1)]
    k = 0
    for tname, items in audio_tracks.items():
        cl = []
        for it in items:
            k += 1; st = _f(it['seq_in']); en = st + max(1, _f(it['dur'])); i0 = _f(it.get('src_in', 0))
            cl.append(f'<clipitem id="x{k}"><name>{escape(os.path.basename(it["file"]))}</name><enabled>TRUE</enabled>'
                      f'<duration>{_f(it["src_dur"])}</duration>{_rate()}<start>{st}</start><end>{en}</end><in>{i0}</in><out>{i0 + en - st}</out>'
                      f'{file_el(it["file"], it["src_dur"], False, True)}'
                      f'<filter><effect><name>Audio Levels</name><effectid>audiolevels</effectid><effectcategory>audiolevels</effectcategory>'
                      f'<effecttype>audiolevels</effecttype><mediatype>audio</mediatype><parameter><parameterid>level</parameterid>'
                      f'<name>Level</name><value>{it.get("vol", 1):.3f}</value></parameter></effect></filter></clipitem>')
        tracks_a.append(''.join(cl))
    fmt = (f'<format><samplecharacteristics>{_rate()}<width>{rw}</width><height>{rh}</height>'
           f'<pixelaspectratio>square</pixelaspectratio><fielddominance>none</fielddominance></samplecharacteristics></format>')
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n<xmeml version="4"><sequence id="seq-1">'
           f'<name>{escape(name)}</name><duration>{_f(total)}</duration>{_rate()}'
           f'<timecode>{_rate()}<string>00:00:00:00</string><frame>0</frame><displayformat>NDF</displayformat></timecode>'
           f'<media><video>{fmt}<track>{"".join(v)}</track></video>'
           f'<audio><numOutputChannels>2</numOutputChannels>' + ''.join(f'<track>{t}</track>' for t in tracks_a) +
           '</audio></media></sequence></xmeml>\n')
    open(path, 'w', encoding='utf-8').write(xml)
    return path
