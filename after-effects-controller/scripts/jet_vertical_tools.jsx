// Baked solutions from the Jet vertical (Eid Al Etihad 55) job, 2026-11-23.
// Load inside an ae-control body:  $.evalFile(new File("C:/Users/MARKETING.USB/.claude/skills/after-effects-controller/scripts/jet_vertical_tools.jsx"));
// Conveyor world model: item pos from a0 (along track, mod LG, speed V) and b (cross offset);
//   a=((a0+V*T-wk*time)%LG)-LG/2; x=960+0.864a+0.503b; y=540-0.503a+0.864b
var JV={LG:6400,V:900,TEND:10.65,HOLE:[960,540,692,1230],BC:0,BR:1250,MT:170,MB:380,MP:90}; // HOLE = ending frame in precomp units (cx,cy,halfW,halfH); BC/BR = b centre/half-range that the frame sees; MT/MB/MP = hole margins tree/building/person. Landscape Jet: HOLE [960,540,2097,1179], BC 0, BR 2050, MT 320, MB 700, MP 120, spread 800/1000/1500; hide via the precomp's own 'ending map' copy (thisComp.layer('ending map'), halfsizes 2105x1189), NOT toComp of the collapsed precomp

function jvFind(n){for(var j=1;j<=app.project.numItems;j++){var x=app.project.item(j);if(x.name==n)return x;}return null;}
function jvLayer(c,n){for(var k=1;k<=c.numLayers;k++)if(c.layer(k).name==n||(c.layer(k).source&&c.layer(k).source.name==n))return c.layer(k);return null;}
// 3D Position/Scale .value throws "divide by zero" here: read via a temp guide text expression.
function jvProbe(c,expr,t){var L=c.layers.addText("x");L.guideLayer=true;L.property("Source Text").expression=expr;var r=L.property("Source Text").valueAtTime(t||0,false).text;L.remove();return r;} // split result on /[\r\n]+/
function jvNum(e,k){var m=e.match(new RegExp("[ ,]"+k+"=(-?[\\d.]+)"));return m?parseFloat(m[1]):0;}
function jvMd(d){var L=JV.LG;d=((d%L)+L)%L;return d>L/2?d-L:d;}
function jvFr(x){return x-Math.floor(x);}
function jvInHole(a0,b,m,wk){var ts=[12,15],H=JV.HOLE;for(var i=0;i<2;i++){var a=((a0+JV.V*JV.TEND-(wk||0)*ts[i])%JV.LG+JV.LG)%JV.LG-JV.LG/2;var x=960+0.864*a+0.503*b,y=540-0.503*a+0.864*b;if(Math.abs(x-H[0])<H[2]+m&&Math.abs(y-H[1])<H[3]+m)return true;}return false;}
function jvSet(P,a0,b,wk){var e=P.expression.replace(/a0=-?[\d.]+/,"a0="+(((a0%JV.LG)+JV.LG)%JV.LG).toFixed(1));if(b!=null)e=e.replace(/b=-?[\d.]+;/,"b="+b.toFixed(1)+";");if(wk!=null)e=e.replace(/wk=-?[\d.]+/,"wk="+wk.toFixed(1));P.expression=e;}
function jvItem(L,pad){var P=L.property("Transform").property("Position"),e=P.expression,s=L.property("Transform").property("Scale").value[0]/100;return {L:L,P:P,a:jvNum(e,"a0"),b:jvNum(e,"b"),wk:jvNum(e,"wk"),w:L.source.width*s+(pad||0),h:L.source.height*s+(pad||0)};}
function jvItems(c,re,pad){var r=[];for(var k=1;k<=c.numLayers;k++){var L=c.layer(k);if(L.enabled&&re.test(L.name)&&L.property("Transform").property("Position").expression.indexOf("a0=")>0)r.push(jvItem(L,pad));}return r;}

// Soft, moving hide: opacity expr that fades items only inside the ending set as it rides in (never a stale/oversized static window).
function jvHideExpr(mapComp,offX,offY,k){return "var a=comp('"+mapComp+"').layer('ending map').toComp([0,0,0]);var cx=(a[0]-("+offX+"))/"+k+",cy=(a[1]-("+offY+"))/"+k+";var p=transform.position;var d=Math.min("+(JV.HOLE[2]+8)+"-Math.abs(p[0]-cx),"+(JV.HOLE[3]+10)+"-Math.abs(p[1]-cy));linear(d,-40,40,100,0);";}

// Even spread for a crop that differs from the original (b band fits the vertical frame).
function jvRedistribute(items,ph,aoff,bmax){var N=items.length,G=JV.LG/N;for(var i=0;i<N;i++)jvSet(items[i].P,(i+0.5+0.3*(jvFr(i*0.754877+ph)-0.5))*G+(aoff||0),JV.BC-bmax+2*bmax*jvFr(i*0.618034+ph));}

// Breathing room for big props (trees/buildings). kind 0=tree 1=building. Repulsion in (a0,b) torus + ending hole.
function jvSpreadBig(big,minTT,minTB,minBB,bclamp){function mind(p,q){return p.k+q.k==0?minTT:(p.k+q.k==1?minTB:minBB);}
 for(var it=0;it<400;it++){var mv=0;for(var i=0;i<big.length;i++)for(var j=i+1;j<big.length;j++){var p=big[i],q=big[j],da=jvMd(q.a-p.a),db=q.b-p.b,d=Math.sqrt(da*da+db*db),m=mind(p,q);if(d<m){if(d<1){da=1;d=1;}var f=(m-d)/2/d;p.a-=da*f;q.a+=da*f;p.b-=db*f;q.b+=db*f;mv++;}}
  for(i=0;i<big.length;i++){var p=big[i],mg=p.k?JV.MB:JV.MT;p.b=Math.max(JV.BC-bclamp,Math.min(JV.BC+bclamp,p.b));if(jvInHole(p.a,p.b,mg)){for(var s=25;s<3000;s+=25){if(!jvInHole(p.a+s,p.b,mg)){p.a+=s;break;}if(!jvInHole(p.a-s,p.b,mg)){p.a-=s;break;}}mv++;}}
  if(!mv)break;}
 for(i=0;i<big.length;i++)jvSet(big[i].P,big[i].a,big[i].b);return it;}

// ZERO collision people (vs people, trees, buildings) until tEnd, slow walk, no running bob.
function jvPlacePeople(ppl,big,tEnd,wkMin,wkVar){var TS=[];for(var t=0;t<=tEnd;t+=0.2)TS.push(t);
 function hit(p,q,qwk){var g=q.t?jvGap({t:"P"},q):0;for(var n=0;n<TS.length;n++){var da=jvMd((p.a-p.wk*TS[n])-(q.a-qwk*TS[n])),db=p.b-q.b,dx=0.864*da+0.503*db,dy=-0.503*da+0.864*db;if(Math.abs(dx)<(p.w+q.w)/2+g&&Math.abs(dy)<(p.h+q.h)/2+g)return true;}return false;}
 function ok(p,pl){if(jvInHole(p.a,p.b,JV.MP,p.wk))return false;for(var j=0;j<big.length;j++)if(hit(p,big[j],0))return false;for(j=0;j<pl.length;j++)if(hit(p,pl[j],pl[j].wk))return false;return true;}
 var pl=[],fail=[];for(var i=0;i<ppl.length;i++){var p=ppl[i],a0=p.a,b0=p.b;p.wk=wkMin+wkVar*jvFr(i*0.618034);var g=ok(p,pl);
  for(var k=1;!g&&k<1500;k++){p.a=(a0+k*61)%JV.LG;p.b=JV.BC-JV.BR+2*JV.BR*jvFr(b0/2500+0.5+k*0.381966);g=ok(p,pl);}
  for(k=1;!g&&k<4000;k++){p.a=(a0+k*37)%JV.LG;p.b=JV.BC-1.2*JV.BR+2.4*JV.BR*jvFr(k*0.381966);g=ok(p,pl);}
  if(!g){fail.push(p.L.name);p.a=a0;p.b=b0;}pl.push(p);jvSet(p.P,p.a,p.b,p.wk);
  p.P.expression=p.P.expression.replace(/-[\d.]+\*Math\.abs\(Math\.sin\(time\*[\d.]+\+/,"-2.5*Math.abs(Math.sin(time*3.2+");}
 return fail;}

// ZERO-COLLISION DISTANCE SYSTEM (Jayson rule 2026-11-23). Types P person, T tree, B building, L landmark.
// GAP = min clear space (precomp px) between sprite boxes, per type pair. Same table for vertical + landscape.
JV.GAP={PP:60,PT:40,PB:60,PL:60,TT:100,BT:150,LT:150,BB:220,BL:220,LL:220};JV.CORE=0.85; // props collide on 85% of sprite box (PNG margins/frond tips)
JV.CLUSTER=1.5; // tree cluster = 2+ other trees closer than CLUSTER x own width (centre to centre)
function jvType(n){if(/^person/.test(n))return "P";if(/^palm/.test(n))return "T";if(/^landmark/.test(n))return "L";if(/^house/.test(n))return "B";return "";} // no chained ?: (ExtendScript mis-parses it)
function jvGap(p,q){var k=[p.t,q.t].sort().join("");return JV.GAP[k]!=null?JV.GAP[k]:60;}
function jvTyped(comps,pad){var r=[];for(var c=0;c<comps.length;c++){var it=jvItems(comps[c],/^(person|palm|house|landmark)/,pad||0);for(var i=0;i<it.length;i++){it[i].t=jvType(it[i].L.name);if(it[i].t!="P"){it[i].wk=0;it[i].w*=JV.CORE;it[i].h*=JV.CORE;}r.push(it[i]);}}return r;}
function jvSep(p,q,t,g){var da=jvMd((p.a-p.wk*t)-(q.a-q.wk*t)),db=p.b-q.b,dx=0.864*da+0.503*db,dy=-0.503*da+0.864*db;return {dx:dx,dy:dy,ox:(p.w+q.w)/2+g-Math.abs(dx),oy:(p.h+q.h)/2+g-Math.abs(dy)};}
// Audit: every pair checked over 0..tEnd (people move, props static). Returns violations + tree clusters.
function jvAudit(items,tEnd){var v=[],TS=[];for(var t=0;t<=tEnd;t+=0.2)TS.push(t);
 for(var i=0;i<items.length;i++)for(var j=i+1;j<items.length;j++){var p=items[i],q=items[j],g=jvGap(p,q),ts=(p.wk||q.wk)?TS:[0];
  for(var n=0;n<ts.length;n++){var s=jvSep(p,q,ts[n],g);if(s.ox>0&&s.oy>0){v.push(p.t+q.t+" "+p.L.name+" x "+q.L.name+" @"+ts[n].toFixed(1));break;}}}
 var T=[];for(i=0;i<items.length;i++)if(items[i].t=="T")T.push(items[i]);var cl=[];
 for(i=0;i<T.length;i++){var nb=0;for(j=0;j<T.length;j++)if(i!=j){var s=jvSep(T[i],T[j],0,0);if(Math.sqrt(s.dx*s.dx+s.dy*s.dy)<JV.CLUSTER*T[i].w)nb++;}if(nb>=2)cl.push(T[i].L.name);}
 return {hits:v,clusters:cl};}
// Solve props (T/B/L): box repulsion with per-type gaps + anti-cluster + ending hole, then people with the same gaps.
function jvSolveProps(items,bclamp){var P=[];for(var i=0;i<items.length;i++)if(items[i].t!="P")P.push(items[i]);
 for(var it=0;it<2000;it++){var mv=0;
  for(i=0;i<P.length;i++)for(var j=i+1;j<P.length;j++){var p=P[i],q=P[j],g=jvGap(p,q);var s=jvSep(p,q,0,g),tc=p.t=="T"&&q.t=="T"&&Math.sqrt(s.dx*s.dx+s.dy*s.dy)<JV.CLUSTER*Math.max(p.w,q.w)*0.75;
   if(tc&&!(s.ox>0&&s.oy>0)){s.ox=s.oy=40;}
   if(s.ox>0&&s.oy>0){var px=0,py=0;if(s.ox<s.oy)px=(s.dx<0?-1:1)*(s.ox/2+2);else py=(s.dy<0?-1:1)*(s.oy/2+2);var da=0.864*px-0.503*py,db=0.503*px+0.864*py;p.a+=da;p.b+=db;q.a-=da;q.b-=db;mv++;}}
  for(i=0;i<P.length;i++){var p=P[i],mg=p.t=="T"?JV.MT:JV.MB;
   if(p.t=="L"&&JV.LMB){p.b=Math.max(JV.BC-JV.LMB,Math.min(JV.BC+JV.LMB,p.b));continue;} // landmarks ride the camera centre line; the moving ending hide covers them at the end
   p.b=Math.max(JV.BC-bclamp,Math.min(JV.BC+bclamp,p.b));if(jvInHole(p.a,p.b,mg)){for(var s2=25;s2<3000;s2+=25){if(!jvInHole(p.a+s2,p.b,mg)){p.a+=s2;break;}if(!jvInHole(p.a-s2,p.b,mg)){p.a-=s2;break;}}mv++;}}
  if(!mv)break;}
 for(i=0;i<P.length;i++)jvSet(P[i].P,P[i].a,P[i].b);return it;}

// Thin a crowd by % without deleting (enabled=false), evenly along the track.
function jvThin(items,cut){items.sort(function(p,q){return p.a-q.a;});var N=items.length;for(var i=0;i<cut;i++)items[Math.floor((i+0.5)*N/cut)].L.enabled=false;}

// Check frames at half res (saveFrameToPng uses comp resolution factor).
function jvFrames(c,times,prefix){var rf=c.resolutionFactor;c.resolutionFactor=[2,2];for(var i=0;i<times.length;i++)c.saveFrameToPng(times[i],new File(prefix+i+".png"));c.resolutionFactor=rf;}


// ===== v2 SPACING SYSTEM (Jayson 2026-11-23) — real on-screen positions per item (own Lg loop), checked over time.
// Landmark-landmark centre distance >= JV.LL3 x landmark width (diameter); tree-tree >= JV.TT2 x tree height; others = JV.GAP box clearance.
// Props run on a long loop (o.lg, e.g. 12800) so nothing repeats and there is room for the spacing; people keep their own Lg.
JV.LL3=3;JV.TT2=2;JV.PTG=80; // people never under a tree: full palm sprite box + 80px
function jvTw(t){var t1=9.5,D=2.3,u=Math.min(Math.max((t-t1)/D,0),1);return t<t1?t:t1+D*(u-u*u*u+u*u*u*u/2);}
function jvXY(p,a0,b,t){var L=p.lg||JV.LG,a=(((a0+JV.V*jvTw(t)-(p.wk||0)*t)%L)+L)%L-L/2;return [960+0.864*a+0.503*b+(p.ox||0),540-0.503*a+0.864*b+(p.oy||0)];}
function jvVis(p,xy,m){var H=JV.HOLE;return Math.abs(xy[0]-H[0])<H[2]+p.w/2+(m||0)&&Math.abs(xy[1]-H[1])<H[3]+p.h/2+(m||0);}
function jvNeed(p,q){if(p.t=="L"&&q.t=="L")return {c:JV.LL3*Math.max(p.W,q.W)};if(p.t=="T"&&q.t=="T")return {c:JV.TT2*Math.max(p.H,q.H)};return {g:jvGap(p,q)};}
function jvTooClose(p,q,dx,dy){var n=jvNeed(p,q);if(n.c)return dx*dx+dy*dy<n.c*n.c;if(p.t+q.t=="PT"||p.t+q.t=="TP"){var pw=p.t=="T"?p.W:p.w,ph=p.t=="T"?p.H:p.h,qw=q.t=="T"?q.W:q.w,qh=q.t=="T"?q.H:q.h;return Math.abs(dx)<(pw+qw)/2+JV.PTG&&Math.abs(dy)<(ph+qh)/2+JV.PTG;}return Math.abs(dx)<(p.w+q.w)/2+n.g&&Math.abs(dy)<(p.h+q.h)/2+n.g;}
function jvPairBad(p,pa,pb,q,qa,qb){var Lp=p.lg||JV.LG,Lq=q.lg||JV.LG;
 if(Lp==Lq&&!p.wk&&!q.wk&&!(p.t==q.t&&(p.t=="L"||p.t=="T"))){var da=(((pa-qa)%Lp)+Lp)%Lp;if(da>Lp/2)da-=Lp;var db=pb-qb;return jvTooClose(p,q,0.864*da+0.503*db,-0.503*da+0.864*db);}
 for(var t=0;t<=12;t+=0.2){var A=jvXY(p,pa,pb,t),B=jvXY(q,qa,qb,t);if(!jvVis(p,A,300)&&!jvVis(q,B,300))continue;if(jvTooClose(p,q,A[0]-B[0],A[1]-B[1]))return true;}return false;}
function jvSeen(p,a0,b){for(var t=0.5;t<=(JV.SEENT||9.4);t+=0.3)if(jvVis(p,jvXY(p,a0,b,t),-0.3*Math.min(p.w,p.h)))return true;return false;}
function jvHoleV2(p,a0,b,m){return jvVis(p,jvXY(p,a0,b,12),m)||jvVis(p,jvXY(p,a0,b,15),m);}
function jvTyped2(comps,offs){var r=[];for(var c=0;c<comps.length;c++){var it=jvItems(comps[c],/^(person|palm|house|landmark)/,0),off=offs&&offs[c]||[0,0];for(var i=0;i<it.length;i++){var p=it[i],TR=p.L.property("Transform"),AP=TR.property("Anchor Point").value,SC=TR.property("Scale").value[0]/100;p.ox=(p.L.source.width/2-AP[0])*SC+off[0];p.oy=(p.L.source.height/2-AP[1])*SC+off[1];p.t=jvType(p.L.name);p.W=p.w;p.H=p.h;p.lg=jvNum(p.P.expression,"Lg")||JV.LG;if(p.t!="P"){p.wk=0;p.w*=JV.CORE;p.h*=JV.CORE;}r.push(p);}}return r;}
function jvSet2(p){var L=p.lg||JV.LG,e=p.P.expression.replace(/Lg=\d+/,"Lg="+L).replace(/a0=-?[\d.]+/,"a0="+((((p.a%L)+L)%L).toFixed(1))).replace(/b=-?[\d.]+;/,"b="+p.b.toFixed(1)+";");if(p.wk)e=e.replace(/wk=-?[\d.]+/,"wk="+p.wk.toFixed(1));p.P.expression=e;}
function jvOffsets(ra,rb,st){var r=[];for(var da=-ra;da<=ra;da+=st)for(var db=-rb;db<=rb;db+=st)r.push([da,db]);r.sort(function(x,y){return x[0]*x[0]+x[1]*x[1]-y[0]*y[0]-y[1]*y[1];});return r;}
// Props: landmarks (on camera centre line |b|<=o.lmb) -> buildings -> trees, each type spread evenly over the stretch the camera passes, then nearest legal spot.
function jvLayoutProps(items,o){var P=[],i,j,placed=[],fail=[];for(i=0;i<items.length;i++)if(items[i].t!="P"){items[i].lg=o.lg;P.push(items[i]);}
 var rank={L:0,B:1,T:2};P.sort(function(p,q){return rank[p.t]-rank[q.t];});
 var A=[];for(var a=0;a<o.lg;a+=50)if(jvSeen(P[0],a,0)&&!jvHoleV2(P[0],a,0,o.mB))A.push(a);
 var OFF=jvOffsets(o.lg/2,o.bclamp*2,100),cnt={},k={},ph={L:0,B:0.33,T:0.17};for(i=0;i<P.length;i++)cnt[P[i].t]=(cnt[P[i].t]||0)+1;
 for(i=0;i<P.length;i++){var p=P[i],n=cnt[p.t],kk=k[p.t]=(k[p.t]||0),bm=p.t=="L"?o.lmb:o.bclamp,m=p.t=="T"?o.mT:o.mB;k[p.t]++;
  var ta=A[Math.min(A.length-1,Math.floor(jvFr((kk+0.5)/n+ph[p.t])*A.length))],tb=p.t=="L"?[0.8,-0.7,0.6,-0.8,0.7,-0.6][kk%6]*bm:(2*jvFr(kk*0.618034+0.31)-1)*bm*0.85,got=false;
  for(j=0;j<OFF.length&&!got;j++){var ca=ta+OFF[j][0],cb=tb+OFF[j][1];if(Math.abs(cb)>bm)continue;if(!jvSeen(p,ca,cb)||jvHoleV2(p,ca,cb,m))continue;if(p.t=="L"&&!jvFull(p,ca,cb))continue;var bad=false;for(var q=0;q<placed.length&&!bad;q++)bad=jvPairBad(p,ca,cb,placed[q],placed[q].a,placed[q].b);if(!bad){p.a=ca;p.b=cb;got=true;}}
  if(!got)fail.push(p.L.name);placed.push(p);jvSet2(p);}
 return fail;}
// People: zero collision vs everything over 0..12 s (own Lg), slow walk, not in the ending.
function jvLayoutPeople(items,o){var pr=[],pp=[],pl=[],fail=[],i;for(i=0;i<items.length;i++)(items[i].t=="P"?pp:pr).push(items[i]);
 for(i=0;i<pp.length;i++){var p=pp[i],a0=p.a,b0=p.b,got=false;p.wk=16+4*jvFr(i*0.618034);
  for(var k=0;k<6000&&!got;k++){var bc=-(0.503*(p.ox||0)+0.864*(p.oy||0)),ca=k?(a0+k*61)%p.lg:a0,cb=k?bc+(2*jvFr(k*0.381966+i*0.1)-1)*o.br:b0;if(Math.abs(cb-bc)>o.br||!jvSeen(p,ca,cb)||jvHoleV2(p,ca,cb,JV.MP))continue;var bad=false,j;
   for(j=0;j<pr.length&&!bad;j++)bad=jvPairBad(p,ca,cb,pr[j],pr[j].a,pr[j].b);for(j=0;j<pl.length&&!bad;j++)bad=jvPairBad(p,ca,cb,pl[j],pl[j].a,pl[j].b);if(!bad){p.a=ca;p.b=cb;got=true;}}
  if(!got){fail.push(p.L.name);p.a=a0;p.b=b0;}pl.push(p);jvSet2(p);p.P.expression=p.P.expression.replace(/-[\d.]+\*Math\.abs\(Math\.sin\(time\*[\d.]+\+/,"-2.5*Math.abs(Math.sin(time*3.2+");}
 return fail;}
function jvAudit2(items){var v=[];for(var i=0;i<items.length;i++)for(var j=i+1;j<items.length;j++){var p=items[i],q=items[j];if(jvPairBad(p,p.a,p.b,q,q.a,q.b))v.push(p.t+q.t+" "+p.L.name+" x "+q.L.name);}return v;}
// Landmarks never cut: whole sprite (full W,H) inside the frame (JV.HOLE = frame half-size in precomp space) for >= JV.FULLS seconds.
JV.FULLM=40;JV.FULLS=0.4;
function jvFull(p,a0,b){var H=JV.HOLE,n=0;for(var t=0;t<=(JV.SEENT||9.4);t+=0.2){var xy=jvXY(p,a0,b,t);if(Math.abs(xy[0]-H[0])+p.W/2+JV.FULLM<=H[2]&&Math.abs(xy[1]-H[1])+p.H/2+JV.FULLM<=H[3]){if(++n*0.2>=JV.FULLS)return true;}else n=0;}return false;}
// Real precomp->frame mapping (precomp layer is 3D-rotated + camera moves). JV.MAP[i] = [ox,oy,ux,uy,vx,vy] at t=i*0.2; JV.FR=[compW,compH].
function jvMapLoad(main,pre){var ip=0;for(var k=1;k<=main.numLayers;k++)if(main.layer(k).source&&main.layer(k).source.name==pre)ip=k; // toComp(p,t) ignores the camera move: probe AT each time instead
 var ex="var L=thisComp.layer("+ip+"),o=L.toComp([960,540,0]),u=L.toComp([1960,540,0]),v=L.toComp([960,1540,0]);[o[0],o[1],(u[0]-o[0])/1000,(u[1]-o[1])/1000,(v[0]-o[0])/1000,(v[1]-o[1])/1000].join(',')";
 var L=main.layers.addText("x");L.guideLayer=true;ex=ex.replace("layer("+ip+")","layer("+(ip+1)+")");L.property("Source Text").expression=ex;var m=[];for(var i=0;i<=60;i++){var a=L.property("Source Text").valueAtTime(i*0.2,false).text.split(",");for(var j=0;j<6;j++)a[j]=parseFloat(a[j]);m.push(a);}L.remove();JV.MAP=m;JV.FR=[main.width,main.height];return m.length;}
function jvFull(p,a0,b){if(!JV.MAP)return false;var n=0;for(var i=0;i*0.2<=(JV.SEENT||9.4);i++){var t=i*0.2,M=JV.MAP[i],xy=jvXY(p,a0,b,t),dx=xy[0]-960,dy=xy[1]-540,X=M[0]+M[2]*dx+M[4]*dy,Y=M[1]+M[3]*dx+M[5]*dy,s=Math.sqrt(M[2]*M[2]+M[3]*M[3]),hw=p.W*s/2+JV.FULLM,hh=p.H*s/2+JV.FULLM;
 if(X-hw>=0&&X+hw<=JV.FR[0]&&Y-hh>=0&&Y+hh<=JV.FR[1]){if(++n*0.2>=JV.FULLS)return true;}else n=0;}return false;}
