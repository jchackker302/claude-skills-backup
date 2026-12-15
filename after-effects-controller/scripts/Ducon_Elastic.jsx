// Ducon Elastic Controller - dockable panel. Window > Ducon_Elastic.jsx
(function (thisObj) {
    var NAMES = ["Elastic Speed", "Elastic Freq", "Elastic Decay"];
    var PRE = { "Soft": [1, 1.6, 5], "Snappy": [1, 2.4, 6], "Bouncy": [1, 3.2, 3.5], "Wild": [1.2, 4.5, 2.2], "Slow": [0.6, 2, 4] };
    var EXPR =
        "var sp=effect(\"Elastic Speed\")(\"Slider\");var fq=effect(\"Elastic Freq\")(\"Slider\");var dc=effect(\"Elastic Decay\")(\"Slider\");\n" +
        "var n=numKeys;var r=value;\n" +
        "if(n>=2){var i=0;if(time>=key(1).time){i=nearestKey(time).index;if(key(i).time>time)i--;}\n" +
        "if(i<1){r=key(1).value;}else{var s=(i>=n)?n-1:i;var a=key(s).value;var b=key(s+1).value;\n" +
        "var t=Math.max(0,time-key(s).time)*sp;var k=1-Math.exp(-dc*t)*Math.cos(2*Math.PI*fq*t);r=a+(b-a)*k;}}\nr";

    function ensureSliders(layer, vals) {
        var fx = layer.property("Effects");
        for (var i = 0; i < 3; i++) {
            var e = fx.property(NAMES[i]);
            if (!e) { e = fx.addProperty("ADBE Slider Control"); e.name = NAMES[i]; }
            if (vals) e.property("Slider").setValue(vals[i]);
        }
    }
    // every selected layer is processed; selected props if any, else Scale. Returns [{l,p}]
    function selProps(comp) {
        var out = [], L = comp.selectedLayers;
        for (var i = 0; i < L.length; i++) {
            var got = 0, P = L[i].selectedProperties;
            for (var j = 0; j < P.length; j++) {
                var p = P[j];
                if (p.propertyType === PropertyType.PROPERTY && p.canSetExpression && p.canSetExpression !== false && p.propertyValueType !== PropertyValueType.NO_VALUE && p.propertyValueType !== PropertyValueType.CUSTOM_VALUE && p.propertyValueType !== PropertyValueType.MARKER && p.propertyValueType !== PropertyValueType.TEXT_DOCUMENT && p.name.indexOf("Elastic") !== 0 && p.name !== "Slider") { out.push({ l: L[i], p: p }); got++; }
            }
            if (!got) out.push({ l: L[i], p: L[i].property("Transform").property("Scale") });
        }
        return out;
    }
    // override ANY existing keys/expression with 2 clean keys (start -> end) + elastic expression
    function rebuild(o, vals) {
        var p = o.p, c = app.project.activeItem, a, b, t0;
        try { p.expression = ""; } catch (e) { }
        if (p.numKeys >= 1) { a = p.keyValue(1); b = p.keyValue(p.numKeys); t0 = p.keyTime(1); }
        else {
            b = p.value; t0 = c.time;
            if (p.name === "Scale") { a = []; for (var d = 0; d < b.length; d++) a.push(0); }
            else if (p.name === "Opacity") a = 0;
            else a = b;
        }
        if (p.numKeys === 1 && p.name !== "Scale") { a = p.value; }
        while (p.numKeys) p.removeKey(1);
        p.setValueAtTime(t0, a); p.setValueAtTime(t0 + 1, b);
        for (var k = 1; k <= 2; k++) { try { p.setInterpolationTypeAtKey(k, KeyframeInterpolationType.LINEAR); } catch (e2) { } }
        ensureSliders(o.l, vals);
        p.expression = EXPR;
    }
    function comp() { var c = app.project.activeItem; return (c && typeof c.numLayers === "number") ? c : null; }

    function build(w) {
        var pnl = (w instanceof Panel) ? w : new Window("palette", "Ducon Elastic", undefined, { resizeable: true });
        pnl.orientation = "column"; pnl.alignChildren = ["fill", "top"]; pnl.spacing = 6; pnl.margins = 8;
        var sl = [];
        var cfg = [["Speed", 0.2, 3, 1, 0], ["Bounce (freq)", 0.5, 8, 2.4, 1], ["Damping (decay)", 0.5, 12, 6, 2]];
        var rows = [];
        for (var q = 0; q < 3; q++) {
            (function (q) {
                var g = pnl.add("group"); g.orientation = "row"; g.alignChildren = ["left", "center"];
                var t = g.add("statictext", undefined, cfg[q][0]); t.preferredSize.width = 100;
                var s = g.add("slider", undefined, cfg[q][3], cfg[q][1], cfg[q][2]); s.preferredSize.width = 130;
                var v = g.add("edittext", undefined, String(cfg[q][3])); v.preferredSize.width = 44;
                s.onChanging = function () { var x = Math.round(s.value * 100) / 100; v.text = String(x); push(); };
                v.onChange = function () { var x = parseFloat(v.text); if (!isNaN(x)) { s.value = x; push(); } };
                sl[q] = { s: s, v: v };
            })(q);
        }
        function vals() { return [sl[0].s.value, sl[1].s.value, sl[2].s.value]; }
        function setUI(a) { for (var i = 0; i < 3; i++) { sl[i].s.value = a[i]; sl[i].v.text = String(a[i]); } }
        function push() {
            var c = comp(); if (!c) return;
            var L = c.selectedLayers; if (!L.length) return;
            app.beginUndoGroup("Elastic live");
            try { for (var i = 0; i < L.length; i++) if (L[i].property("Effects").property(NAMES[0])) ensureSliders(L[i], vals()); } catch (e) { }
            app.endUndoGroup();
        }
        var pg = pnl.add("group"); pg.orientation = "row";
        for (var nm in PRE) (function (nm) {
            var b = pg.add("button", undefined, nm); b.preferredSize.width = 52;
            b.onClick = function () { setUI(PRE[nm]); push(); };
        })(nm);

        var b1 = pnl.add("button", undefined, "APPLY elastic to ALL selected layers (overrides keys)");
        b1.onClick = function () {
            var c = comp(); if (!c) { alert("Open a comp"); return; }
            var P = selProps(c); if (!P.length) { alert("Select layer(s) first."); return; }
            var V = vals(), bad = [];
            app.beginUndoGroup("Apply Elastic");
            for (var i = 0; i < P.length; i++) { try { rebuild(P[i], V); } catch (e) { bad.push(P[i].l.name + ": " + e); } }
            app.endUndoGroup();
            if (bad.length) alert("Skipped:\n" + bad.join("\n"));
        };
        var b2 = pnl.add("button", undefined, "POP 0 > 100 on Scale (selected layers, at CTI)");
        b2.onClick = function () {
            var c = comp(); if (!c) return; var L = c.selectedLayers; if (!L.length) { alert("Select layer(s)"); return; }
            var V = vals(), bad = [];
            app.beginUndoGroup("Elastic Pop");
            for (var i = 0; i < L.length; i++) {
                try {
                    var sc = L[i].property("Transform").property("Scale"); sc.expression = "";
                    var full = sc.numKeys ? sc.keyValue(sc.numKeys) : sc.value;
                    while (sc.numKeys) sc.removeKey(1);
                    var z = []; for (var d = 0; d < full.length; d++) z.push(0);
                    sc.setValueAtTime(c.time, z); sc.setValueAtTime(c.time + 1, full);
                    for (var k = 1; k <= 2; k++) sc.setInterpolationTypeAtKey(k, KeyframeInterpolationType.LINEAR);
                    ensureSliders(L[i], V); sc.expression = EXPR;
                } catch (e) { bad.push(L[i].name + ": " + e); }
            }
            app.endUndoGroup();
            if (bad.length) alert("Skipped:\n" + bad.join("\n"));
        };
        var b3 = pnl.add("button", undefined, "REMOVE elastic (selected props)");
        b3.onClick = function () {
            var c = comp(); if (!c) return; var P = selProps(c);
            app.beginUndoGroup("Remove Elastic"); for (var i = 0; i < P.length; i++) { try { P[i].p.expression = ""; } catch (e) { } } app.endUndoGroup();
        };
        pnl.add("statictext", undefined, "Move sliders live: layer needs Apply first.", { multiline: true });
        pnl.layout.layout(true);
        pnl.onResizing = pnl.onResize = function () { this.layout.resize(); };
        return pnl;
    }
    var w = build(thisObj);
    if (w instanceof Window) { w.center(); w.show(); }
})(this);
