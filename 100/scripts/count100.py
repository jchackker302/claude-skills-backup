import re,sys
t=open(sys.argv[1],encoding="utf-8").read()
L=t.splitlines()
b=[l for l in L if re.match(r"\s*[-•*]\s+\S",l)]
body=[re.sub(r"^\s*[-•*]\s+","",l).strip() for l in b]
bad=[]
ARABIC=r"[؀-ۿݐ-ݿࢠ-ࣿﭐ-﷿ﹰ-﻿]"
VAGUE=r"\b(something|someone|stuff|things|maybe|some|several|various|etc|kind of|sort of|amazing|stunning|powerful|vibe|journey|magical|epic)\b"
if len(b)<2:bad.append("needs bullet points (- ...), found %d"%len(b))
if [l for l in L if re.match(r"\s*\d+[.)]\s",l)]:bad.append("numbered lines found: use bullets, no numbering")
if [l for l in L if re.search(ARABIC,l)]:bad.append("Arabic script found: output must be English only, translate the meaning")
if [l for l in L if re.search(r"\b\d{1,2}:\d{2}\b",l)]:bad.append("timestamp found: none unless asked")
n=sum(len(s.split()) for s in body)
if n>100:bad.append("%d words, max 100: trim %d"%(n,n-100))
for i,s in enumerate(body,1):
    if not s[:1].isupper() and s[:1]!='"':bad.append("bullet %d: must start with a capital letter"%i)
    if not re.search(r"[.!?\"]$",s):bad.append("bullet %d: must end with . ! ? or a quote mark"%i)
    if s.count('"')%2:bad.append("bullet %d: unbalanced quote marks"%i)
    if '"' in s and not re.search(r"(Text|VO):\s*\"",s) and not re.search(r"^End card\.\s*(Text|VO):\s*\"",s):bad.append("bullet %d: quoted line needs a Text: or VO: label"%i)
    if re.search(VAGUE,s,re.I):bad.append("bullet %d: vague word: %s"%(i,re.search(VAGUE,s,re.I).group(0)))
    if len(s.split())>25:bad.append("bullet %d: %d words, one event max 25"%(i,len(s.split())))
    if len(re.findall(r"\band\b",s,re.I))>1:bad.append("bullet %d: more than one event (two 'and')"%i)
    if "  " in s:bad.append("bullet %d: double space"%i)
for x in bad:print("FAIL:",x)
print("Words: %d/100 (%s), bullets: %d"%(n,"FAIL" if bad else "PASS",len(b)));sys.exit(1 if bad else 0)
