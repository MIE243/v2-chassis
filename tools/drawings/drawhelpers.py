
import os, math
nul = VARIANT(pythoncom.VT_DISPATCH, None)
def L(): return VARIANT(pythoncom.VT_BYREF | pythoncom.VT_I4, 0)
def arr8(xs): return VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, list(xs))
PROJ = r"C:\Users\M0obo\OneDrive\Desktop\MIE243\v2-chassis"
TPL = PROJ + r"\Drawings\Template\v2 Drawing Template.drwdot"
DRWDIR = PROJ + r"\Drawings"
BOM_T = os.path.join(app.GetExecutablePath, r"lang\english\bom-standard.sldbomtbt")
def mm(a): return [x * 1000 for x in a]
def outline(v): return mm(v.GetOutline)
def place(v, cx, cy):
    o = outline(v); p = mm(v.Position)
    v.Position = arr8([(p[0] + cx - (o[0] + o[2]) / 2) / 1000, (p[1] + cy - (o[1] + o[3]) / 2) / 1000])
def sel_view(drw, v):
    drw.ClearSelection2(True); return drw.Extension.SelectByID2(v.GetName2, "DRAWINGVIEW", 0, 0, 0, False, 0, nul, 0)
def model_view(drw, path, name, x, y, scale=None, cfg=None):
    v = drw.CreateDrawViewFromModelView3(path, name, x / 1000, y / 1000, 0)
    if cfg: v.ReferencedConfiguration = cfg
    if scale: v.UseSheetScale = False; v.ScaleDecimal = scale
    else: v.UseSheetScale = True
    return v
def unfold(drw, base, x, y):
    sel_view(drw, base); v = drw.CreateUnfoldedViewAt3(x / 1000, y / 1000, 0, False); drw.ClearSelection2(True); return v
def sheet_note(drw, text, x, y):
    try: drw.ActivateSheet(drw.GetCurrentSheet.GetName)
    except Exception: pass
    drw.EditSheet; drw.ClearSelection2(True)
    n = drw.InsertNote(text)
    if n is not None: n.GetAnnotation.SetPosition2(x / 1000, y / 1000, 0)
    drw.ClearSelection2(True); return n
def title_block(drw, title, partno, material="SEE BOM", sheet="SHEET 1 OF 1", date="2026-12-03"):
    rep = {"MIE243 DESIGN TEAM": "GROUP 19", "DRAWING TITLE": title, "XXX": partno, "MATERIAL": material, "2017-10-06": date, "SHEET 1 OF 1": sheet}
    drw.EditTemplate; done = []
    for n in list(drw.GetFirstView.GetNotes or []):
        t = n.GetText.strip()
        if t in rep:
            n.SetText(rep[t]); done.append(t)
            if t == "DRAWING TITLE" and len(title) > 18:
                try:
                    a = n.GetAnnotation; tf = a.GetTextFormat(0); tf.CharHeight = tf.CharHeight * 18.0 / len(title); a.SetTextFormat(0, False, tf)
                except Exception: pass
    drw.EditSheet; return done
def views(drw):
    out = []; v = drw.GetFirstView.GetNextView
    while v is not None: out.append(v); v = v.GetNextView
    return out
def save_drawing(drw, name):
    path = os.path.join(DRWDIR, name + ".SLDDRW")
    drw.ForceRebuild3(False)
    e, w = L(), L(); ok = drw.Extension.SaveAs(path, 0, 1, nul, e, w)
    os.makedirs(os.path.join(DRWDIR, "PDF"), exist_ok=True)
    pdf = os.path.join(DRWDIR, "PDF", name + ".PDF")
    e2, w2 = L(), L(); ok2 = drw.Extension.SaveAs(pdf, 0, 3, nul, e2, w2)
    return {"saved": [ok, e.value, w.value], "pdf": [ok2, e2.value, pdf]}
def bom_on(drw, view, x, y, bomtype, cfg_names, show, anchor=2):
    bom = view.InsertBomTable5(False, x / 1000, y / 1000, anchor, bomtype, show, BOM_T, False, 0, False, False)
    if bom is None: bom = view.InsertBomTable5(False, x / 1000, y / 1000, anchor, bomtype, "", BOM_T, False, 0, False, False)
    if bom is None: return None
    feat = bom.BomFeature; feat.FollowAssemblyOrder2 = True
    feat.SetConfigurations(False, VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_BOOL, [n == show for n in cfg_names]), VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_BSTR, list(cfg_names)))
    drw.ForceRebuild3(False)
    return bom
def bom_rows(bom):
    return [[str(bom.Text(r, c)) for c in range(bom.ColumnCount)] for r in range(bom.RowCount)]

def autoballoon(drw, view):
    sel_view(drw, view)
    o = drw.CreateAutoBalloonOptions
    o.Layout = 1; o.ReverseDirection = False; o.IgnoreMultiple = True; o.InsertMagneticLine = False
    o.LeaderAttachmentToFaces = True; o.Style = 1; o.Size = 2; o.UpperTextContent = 1; o.Layername = "-None-"
    o.ItemNumberStart = 1; o.ItemNumberIncrement = 1
    bal = drw.AutoBalloon5(o); drw.ClearSelection2(True); return len(bal or [])

def xf_view(v):
    a = list(v.ModelToViewTransform.ArrayData)
    R = a[0:9]; t = a[9:12]; s = a[12]
    def f(p):
        # rotation by columns (GOTCHAS 10): x' = R0*x + R3*y + R6*z
        x = R[0]*p[0] + R[3]*p[1] + R[6]*p[2]; y = R[1]*p[0] + R[4]*p[1] + R[7]*p[2]
        return (1000*(s*x + t[0]), 1000*(s*y + t[1]))
    return f
def view_edges(v):
    f = xf_view(v); out = []
    for e in list(v.GetVisibleEntities2(nul, 1) or []):
        c = e.GetCurve
        if c is None: continue
        if c.IsCircle:
            cp = list(c.CircleParams); cx, cy = f(cp[0:3]); r = cp[6] * 1000 * v.ScaleDecimal
            out.append(("C", e, cx, cy, r))
        elif c.IsLine:
            p = list(e.GetCurveParams2); a = f(p[0:3]); b = f(p[3:6])
            out.append(("L", e, a[0], a[1], b[0], b[1]))
    return out
def dim_ents(drw, v, ents, x, y):
    drw.ClearSelection2(True)
    for i, e in enumerate(ents): v.SelectEntity(e, i > 0)
    d = drw.AddDimension2(x / 1000, y / 1000, 0); drw.ClearSelection2(True); return d
def dval(d): return round(d.GetDimension2(0).SystemValue * 1000, 2)

SHEET_BOX = (10, 10, 410, 287)
TITLE_BOX = (232, 5, 414, 64)
def box_note(n):
    try:
        e = list(n.GetExtent); return (e[0]*1000, e[1]*1000, e[3]*1000, e[4]*1000)
    except Exception: return None
def table_box(t):
    a = t.GetAnnotation; p = list(a.GetPosition)
    w = sum(t.GetColumnWidth(i) for i in range(t.ColumnCount)) * 1000
    h = sum(t.GetRowHeight(i) for i in range(t.RowCount)) * 1000
    x, y = p[0]*1000, p[1]*1000
    try: bomish = t.Type == 2
    except Exception: bomish = True
    return (x - w, y - h, x, y) if bomish else (x, y - h, x + w, y)   # BOMs inserted top-right, general tables top-left
def overlap(a, b, pad=0.5):
    return not (a[2] <= b[0] + pad or b[2] <= a[0] + pad or a[3] <= b[1] + pad or b[3] <= a[1] + pad)
def items(drw):
    out = []
    sh = drw.GetFirstView
    for t in list(sh.GetTableAnnotations or []):
        out.append(("table", "table", table_box(t)))
    for n in list(sh.GetNotes or []):
        b = box_note(n)
        if b: out.append(("note", n.GetText[:20], b))
    v = sh.GetNextView
    while v is not None:
        vn = v.GetName2
        out.append(("view", vn, tuple(outline(v))))
        for t in list(v.GetTableAnnotations or []):
            out.append(("table", vn + ":table", table_box(t)))
        for n in list(v.GetNotes or []):
            b = box_note(n)
            if n.IsBomBalloon:
                p = list(n.GetAnnotation.GetPosition); out.append(("balloon", vn + ":" + n.GetText[:16], (p[0]*1000-4, p[1]*1000-4, p[0]*1000+4, p[1]*1000+4)))
            elif b: out.append(("note", vn + ":" + n.GetText[:16], b))
        for dd in list(v.GetDisplayDimensions or []):
            try:
                p = list(dd.GetAnnotation.GetPosition); out.append(("dim", vn + ":dim", (p[0]*1000-6, p[1]*1000-2, p[0]*1000+6, p[1]*1000+2)))
            except Exception: pass
        v = v.GetNextView
    return out
def collisions(drw):
    its = [i for i in items(drw) if all(x == x for x in i[2])]; bad = []
    for i, a in enumerate(its):
        b = a[2]
        if b[0] < SHEET_BOX[0] or b[1] < SHEET_BOX[1] - 5 or b[2] > SHEET_BOX[2] + 3 or b[3] > SHEET_BOX[3]: bad.append(["outside sheet", a[1], [round(x) for x in b]])
        if a[0] != "note" or not a[1].startswith(("SHEET", "SCALE")):
            if overlap(b, TITLE_BOX) and a[0] in ("view", "table", "balloon", "dim"): bad.append(["title block", a[1], [round(x) for x in b]])
        for c in its[i+1:]:
            if a[0] == "view" and c[0] in ("balloon", "dim", "note") and c[1].startswith(a[1] + ":"): continue
            if c[0] == "view" and a[0] in ("balloon", "dim", "note") and a[1].startswith(c[1] + ":"): continue
            if overlap(b, c[2]): bad.append([a[0] + "/" + c[0], a[1], c[1]])
    return bad

def _mk(a, scale_ix=12):
    R = a[0:9]; t = a[9:12]; s = a[scale_ix] if len(a) > scale_ix else 1.0
    return lambda p: (s*(R[0]*p[0] + R[3]*p[1] + R[6]*p[2]) + t[0], s*(R[1]*p[0] + R[4]*p[1] + R[7]*p[2]) + t[1], s*(R[2]*p[0] + R[5]*p[1] + R[8]*p[2]) + t[2])
def model_comp(v, c):
    m = v.ReferencedDocument
    key = c.Name2.split("/", 1)[1] if "/" in c.Name2 else c.Name2
    for x in (m.GetComponents(False) or ()):
        if x.Name2 == key: return x
def comp_to_sheet(v, c):
    mc = model_comp(v, c)
    fc = _mk(list(mc.Transform2.ArrayData)) if mc is not None else (lambda p: p)
    fv = _mk(list(v.ModelToViewTransform.ArrayData))
    return lambda p: tuple(1000 * x for x in fv(fc(p))[:2])
def comp_edges(v, c):
    f = comp_to_sheet(v, c); out = []
    for e in list(v.GetVisibleEntities2(c, 1) or []):
        cu = e.GetCurve
        if cu is None: continue
        if cu.IsCircle:
            cp = list(cu.CircleParams); x, y = f(cp[0:3]); out.append(("C", e, x, y, cp[6]*1000*v.ScaleDecimal))
        elif cu.IsLine:
            p = list(e.GetCurveParams2); a = f(p[0:3]); b = f(p[3:6]); out.append(("L", e, a[0], a[1], b[0], b[1]))
    return out
def vis_comps(v, key):
    return [c for c in list(v.GetVisibleComponents or []) if key.lower() in c.Name2.lower()]

def delete_balloons(drw, view):
    drw.ClearSelection2(True); n_ = 0
    for n in list(view.GetNotes or []):
        if n.IsBomBalloon:
            if drw.Extension.SelectByID2(n.GetName + "@" + view.GetName2, "NOTE", 0, 0, 0, True, 0, nul, 0): n_ += 1
    if n_: drw.EditDelete()
    drw.ClearSelection2(True); return n_
def move_table(t, x_right, y_top):
    t.GetAnnotation.SetPosition2(x_right / 1000, y_top / 1000, 0)
def all_comp_edges(v, key):
    out = []
    for c in vis_comps(v, key): out += [(c.Name2,) + e for e in comp_edges(v, c)]
    return out

def finish(drw, name):
    r = save_drawing(drw, name); r["coll"] = collisions(drw)
    app.CloseDoc(drw.GetTitle); return r

def balloon_texts(view):
    return [(n, n.GetText.strip()) for n in list(view.GetNotes or []) if n.IsBomBalloon]
def bom_items(bom):
    return {str(bom.Text(r, 0)).strip(): str(bom.Text(r, 1)).strip() for r in range(1, bom.RowCount)}
def balloon_edge(drw, v, comp, x, y):
    es = list(v.GetVisibleEntities2(comp, 1) or [])
    if not es: return None
    drw.ClearSelection2(True); v.SelectEntity(es[len(es)//2], False)
    bo = drw.Extension.CreateBalloonOptions; bo.Style = 1; bo.Size = 2; bo.UpperTextContent = 1; bo.ShowQuantity = False
    n = drw.Extension.InsertBOMBalloon2(bo); drw.ClearSelection2(True)
    if n is not None: n.GetAnnotation.SetPosition2(x / 1000, y / 1000, 0)
    return n
def fix_balloons(drw, bom, vlist):
    """delete '*' balloons, then balloon every BOM item that has none, in the first view of vlist where it shows."""
    log = []
    for v in vlist:
        stars = [n for n, t in balloon_texts(v) if not t or t == "*"]
        if stars:
            drw.ClearSelection2(True)
            for n in stars: drw.Extension.SelectByID2(n.GetName + "@" + v.GetName2, "NOTE", 0, 0, 0, True, 0, nul, 0)
            drw.EditDelete(); log.append(["deleted *", v.GetName2, len(stars)])
    have = set()
    for v in vlist: have |= {t for _, t in balloon_texts(v)}
    for item, pn in bom_items(bom).items():
        if item in have: continue
        done = False
        for v in vlist:
            for c in list(v.GetVisibleComponents or []):
                leaf = c.Name2.split("/")[-1]
                # top-level BOM: match the component at depth 1 (module); parts BOM: match the leaf
                segs = c.Name2.split("/")
                names = [s.rsplit("-", 1)[0] for s in segs]
                if pn in names:
                    o = outline(v); bx = o[0] - 8 if len(have) % 2 else o[2] + 8
                    n = balloon_edge(drw, v, c, bx, (o[1] + o[3]) / 2 + 6 * (len(log) % 5))
                    if n is not None: log.append(["ballooned", item, pn, v.GetName2, n.GetText]); have.add(item); done = True; break
            if done: break
        if not done: log.append(["no balloon", item, pn])
    return log

def set_bom_cfg(drw, bom, cfg_names, show):
    feat = bom.BomFeature
    feat.SetConfigurations(False, VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_BOOL, [n == show for n in cfg_names]), VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_BSTR, list(cfg_names)))
    drw.ForceRebuild3(False)
def open_drw(name):
    e, w = L(), L(); return app.OpenDoc6(os.path.join(DRWDIR, name + ".SLDDRW"), 3, 1, "", e, w)

SCALES = [(2,1),(1,1),(1,1.5),(1,2),(1,2.5),(1,4),(1,5),(1,8),(1,10)]
def to_sketch(v, X, Y):
    xf = list(v.GetXform); a = v.Angle; s = xf[2]
    dx, dy = X / 1000 - xf[0], Y / 1000 - xf[1]
    c, sn = math.cos(-a), math.sin(-a)
    return ((c * dx - sn * dy) / s, (sn * dx + c * dy) / s)
def model_to_sheet_raw(v, p_mm):
    f = _mk(list(v.ModelToViewTransform.ArrayData)); r = f([x / 1000 for x in p_mm]); return (r[0]*1000, r[1]*1000)
def model_to_sheet(v, p_mm):
    return model_to_sheet_raw(v, p_mm)
def circled(n):
    try: n.SetBalloon(1, 2)
    except Exception: pass
    return n
def section_through(drw, v, p1, p2, at, label="A", opts=0):
    """cutting line through model points p1, p2 (mm, model frame of the view)"""
    a, b = model_to_sheet(v, p1), model_to_sheet(v, p2)
    sm = drw.SketchManager; drw.ActivateView(v.GetName2); drw.ClearSelection2(True)
    s1, s2 = to_sketch(v, *a), to_sketch(v, *b)
    ln = sm.CreateLine(s1[0], s1[1], 0, s2[0], s2[1], 0)
    drw.ClearSelection2(True); ln.Select4(False, nul)
    sv = drw.CreateSectionViewAt5(at[0] / 1000, at[1] / 1000, 0, label, opts, VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_DISPATCH, []), 0)
    drw.ClearSelection2(True); return sv
def fit_scale(w, h, W, H):
    for n, d in SCALES:
        if w * n / d <= W and h * n / d <= H: return n, d
    return SCALES[-1]
def style_bom(drw, bom, widths=(0.011, 0.055, 0.075, 0.011), ch=0.0025, rowh=0.0048):
    tf = bom.GetTextFormat; tf.CharHeight = ch; bom.SetTextFormat(False, tf)
    for c, wd in enumerate(widths[:bom.ColumnCount]): bom.SetColumnWidth(c, wd, 0)
    drw.EditRebuild3
    for r in range(bom.RowCount): bom.SetRowHeight(r, rowh, 0)
def hide_rows(bom, words):
    hidden = []
    o = bom._oleobj_; did = o.GetIDsOfNames("RowHidden")
    for r in range(bom.RowCount - 1, 0, -1):
        pn = str(bom.Text(r, 1))
        if any(w.lower() in pn.lower() for w in words):
            try: o.Invoke(did, 0, pythoncom.DISPATCH_PROPERTYPUT, False, r, True); hidden.append(pn)
            except Exception as e: hidden.append("FAIL " + pn + " " + str(e)[:60])
    return hidden
NOT_PARTS = ["Belt1", "ChainPath", "_Layout", "Master_Geometry", "Master Geometry"]
def asm_sheet(name, asm, cfg, title, partno, axis, note=None, cut_label="A", sec_opts=1, hide=("_Layout", "Master_Geometry", "ChainPath", "Belt1"), base="*Top", angle=90):
    """module sheet: base view rotated so the shafts run horizontally, section through 'axis' (two model points, mm),
    isometric, parts-only BOM above the title block, balloons without quantity."""
    m = app.GetOpenDocumentByName(asm)
    cfgs = list(m.GetConfigurationNames) if m is not None else [cfg]
    drw = app.NewDocument(TPL, 0, 0, 0)
    prep(drw)
    top_ = model_view(drw, asm, base, 110, 230, cfg=cfg)
    drw.GetCurrentSheet.SetScale(1, 1, False, False); top_.UseSheetScale = True
    log = {"hidden_top": hide_in_view(top_, hide)}
    top_.Angle = math.radians(angle); drw.EditRebuild3
    o = outline(top_); w, h = o[2] - o[0], o[3] - o[1]
    n, d = fit_scale(w, h, 215, 100)
    drw.GetCurrentSheet.SetScale(n, d, False, False); drw.EditRebuild3
    place(top_, 118, 236); drw.EditRebuild3
    o = outline(top_)
    sec = None
    if axis is None:
        log["scale"] = [n, d]; log["sec"] = False
    if axis is not None:
      a, b = model_to_sheet(top_, axis[0]), model_to_sheet(top_, axis[1])
      # extend the cut across the whole view along the axis direction
      dx, dy = b[0] - a[0], b[1] - a[1]; ln = math.hypot(dx, dy) or 1; ux, uy = dx / ln, dy / ln
      span = (abs(ux) * (o[2] - o[0]) + abs(uy) * (o[3] - o[1])) + 12
      mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
      p1 = (mx - ux * span / 2, my - uy * span / 2); p2 = (mx + ux * span / 2, my + uy * span / 2)
      sm = drw.SketchManager; drw.ActivateView(top_.GetName2); drw.ClearSelection2(True)
      s1, s2 = to_sketch(top_, *p1), to_sketch(top_, *p2)
      lnn = sm.CreateLine(s1[0], s1[1], 0, s2[0], s2[1], 0); drw.ClearSelection2(True); lnn.Select4(False, nul)
      sec = drw.CreateSectionViewAt5(118 / 1000, 135 / 1000, 0, cut_label, sec_opts | 4 | 64, VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_DISPATCH, []), 0)
      drw.ClearSelection2(True); drw.EditRebuild3
      log["scale"] = [n, d]; log["sec"] = sec is not None
      if sec is not None:
          log["hidden_sec"] = hide_in_view(sec, hide); drw.EditRebuild3
          drw.ForceRebuild3(False)
          log["hatch_bodies"] = vary_hatch(sec)
          os_ = outline(sec)
          if (os_[3] - os_[1]) > (os_[2] - os_[0]) * 1.3:   # came out upright: turn it to match the parent
              sec.Angle = math.radians(90); drw.EditRebuild3
          place(sec, 118, 128); drw.EditRebuild3
    bom = bom_on(drw, top_, 408, 190, 1, cfgs, cfg, 2)
    bom_top = 150
    if bom is not None:
        log["matcol"] = add_material_col(bom)
        style_bom(drw, bom, widths=(0.010, 0.050, 0.064, 0.020, 0.010)); log["hidden_rows"] = hide_rows(bom, NOT_PARTS)
        th = sum(bom.GetRowHeight(i) for i in range(bom.RowCount)) * 1000
        move_table(bom, 408, 66 + th + 1); drw.EditRebuild3
        bom_top = 66 + th + 1; log["bom_rows"] = bom.RowCount - 1; log["bom_top"] = round(bom_top)
    # isometric in the space left above the BOM, right-hand column
    iso = model_view(drw, asm, "*Isometric", 330, 240, cfg=cfg)
    log["hidden_iso"] = hide_in_view(iso, hide)
    iso.UseSheetScale = False; iso.ScaleDecimal = n / d; drw.EditRebuild3
    left = max([outline(top_)[2]] + ([outline(sec)[2]] if sec is not None else [])) + 22
    left = min(max(left, 165), 250)
    reg_h = max(282 - (bom_top + 14), 40); reg_w = 400 - left
    oi = outline(iso); k = min(reg_w / max(oi[2]-oi[0], 1), reg_h / max(oi[3]-oi[1], 1))
    iso.ScaleDecimal = snap_scale(iso.ScaleDecimal * k); drw.EditRebuild3
    place(iso, (left + 400) / 2, (bom_top + 10 + 282) / 2); drw.EditRebuild3
    if bom is not None:
        many = bom.RowCount - 1 > 12
        order = [top_, sec, iso] if many else [iso, sec, top_]
        order = [v for v in order if v is not None]; done = []
        for v in order:
            want = None if not done else set(it for it, _ in missing_items(drw, bom, done))
            if want is not None and not want: break
            ov = outline(v); roomT = ov[3] + 16 < 283
            sd = (("L", "R", "T") if roomT else ("L", "R")) if v is top_ else (("L", "R", "B") if v is sec else (("L", "R", "T", "B") if roomT else ("L", "R", "B")))
            log["balloons_" + v.GetName2] = balloon_view2(drw, v, bom, want=want, sides=sd); done.append(v)
        miss = missing_items(drw, bom, order)
        log["missing"] = miss
    log["dedup"] = dedupe_balloons(drw)
    title_block(drw, title, partno)
    label_view(drw, top_, "TOP VIEW")
    label_view(drw, iso, "ISOMETRIC  SCALE 1:%g" % round(1 / iso.ScaleDecimal, 1))
    full = note or ""
    if bom is not None and miss:
        full += ("\nITEM %s IS" % miss[0][0] if len(miss) == 1 else "\nITEMS " + ", ".join(it for it, _ in miss) + " ARE") + " NOT VISIBLE IN ANY VIEW OF THIS SHEET (INSIDE OTHER PARTS)."
    if full: free_note(drw, wrap(full.strip(), 80), [(12, 44), (12, 56), (12, 66)])
    drw.ForceRebuild3(False)
    log["fin"] = finish(drw, name)
    return log

def hide_in_view(v, words):
    hid = []
    def walk(dc):
        for ch in list(dc.GetChildren or []):
            c = ch.Component
            nm = c.Name2 if c is not None else ""
            if any(w.lower() in nm.lower() for w in words):
                ch.Visible = False; hid.append(nm)
            else: walk(ch)
    walk(v.RootDrawingComponent); return hid
def leaf_name(c): return c.Name2.split("/")[-1].rsplit("-", 1)[0]
def balloon_view(drw, v, bom, want=None, gap=9.0):
    """one balloon per BOM item visible in v (no quantity); arranged in two columns beside the view."""
    items = bom_items(bom); by_pn = {pn: it for it, pn in items.items()}
    have = set(t for _, t in balloon_texts(v)); made = []
    o = outline(v); cx = (o[0] + o[2]) / 2
    for c in list(v.GetVisibleComponents or []):
        segs = [s.rsplit("-", 1)[0] for s in c.Name2.split("/")]
        it = next((by_pn[s] for s in segs if s in by_pn), None)
        if it is None:
            try: stem = os.path.splitext(os.path.basename(c.GetPathName))[0]
            except Exception: stem = ""
            it = next((i_ for p_, i_ in by_pn.items() if p_ and stem.startswith(p_)), None)
        if it is None or it in have or (want is not None and it not in want): continue
        es = list(v.GetVisibleEntities2(c, 1) or [])
        if not es: continue
        drw.ClearSelection2(True); v.SelectEntity(es[len(es) // 2], False)
        bo = drw.Extension.CreateBalloonOptions; bo.Style = 1; bo.Size = 2; bo.UpperTextContent = 1; bo.ShowQuantity = False
        n = drw.Extension.InsertBOMBalloon2(bo); drw.ClearSelection2(True)
        if n is None: continue
        have.add(it); made.append(n)
    # arrange: attach points -> left/right columns ordered by y
    pts = []
    for n in [x for x, _ in balloon_texts(v)]:
        a = n.GetAnnotation
        try: lp = list(a.GetLeaderPointsAtIndex(0)); ax, ay = lp[-3] * 1000, lp[-2] * 1000
        except Exception: p = list(a.GetPosition); ax, ay = p[0] * 1000, p[1] * 1000
        pts.append((n, ax, ay))
    L_ = sorted([p for p in pts if p[1] < cx], key=lambda p: -p[2]); R_ = sorted([p for p in pts if p[1] >= cx], key=lambda p: -p[2])
    for col, xcol in ((L_, o[0] - 8), (R_, o[2] + 8)):
        if not col: continue
        ys = [p[2] for p in col]; top = min(max(ys[0], o[1] + gap * (len(col) - 1)), o[3])
        y = top
        for n, ax, ay in col:
            yy = min(ay, y); n.GetAnnotation.SetPosition2(xcol / 1000, yy / 1000, 0); y = yy - gap
    return len(made)
def missing_items(drw, bom, vlist):
    have = set()
    for v in vlist: have |= set(t for _, t in balloon_texts(v))
    vis = set()
    o = bom._oleobj_; did = o.GetIDsOfNames("RowHidden")
    for r in range(1, bom.RowCount):
        try: hid = o.Invoke(did, 0, pythoncom.DISPATCH_PROPERTYGET, True, r)
        except Exception: hid = False
        if not hid: vis.add(str(bom.Text(r, 0)).strip())
    return [(it, pn) for it, pn in bom_items(bom).items() if it not in have and it in vis]
def wrap(text, n=88):
    out = []
    for para in text.split("\n"):
        line = ""
        for w_ in para.split(" "):
            if len(line) + len(w_) + 1 > n and line: out.append(line); line = w_
            else: line = (line + " " + w_).strip()
        out.append(line)
    return "\n".join(out)

def prep(drw):
    ext = drw.Extension
    ext.SetUserPreferenceToggle(198, 0, True)
    for t in (4, 5, 6, 7, 195, 196): ext.SetUserPreferenceToggle(t, 0, False)

def put_text(tbl, r, c, text):
    o = tbl._oleobj_; o.Invoke(o.GetIDsOfNames("Text"), 0, pythoncom.DISPATCH_PROPERTYPUT, False, r, c, text)
def data_table(drw, x, y, rows, widths, ch=0.0025, rowh=0.0048):
    """top-left at (x, y) mm; rows = list of lists of strings"""
    t = drw.InsertTableAnnotation2(False, x / 1000, y / 1000, 1, "", len(rows), len(rows[0]))
    if t is None: return None
    for r, row in enumerate(rows):
        for c, v in enumerate(row): put_text(t, r, c, str(v))
    tf = t.GetTextFormat; tf.CharHeight = ch; t.SetTextFormat(False, tf)
    for c, wd in enumerate(widths): t.SetColumnWidth(c, wd / 1000, 0)
    drw.EditRebuild3
    for r in range(len(rows)): t.SetRowHeight(r, rowh, 0)
    return t
def tbl_size(t):
    return (sum(t.GetColumnWidth(i) for i in range(t.ColumnCount)) * 1000, sum(t.GetRowHeight(i) for i in range(t.RowCount)) * 1000)
def make_asm(path, mods):
    """mods: [(module file stem, cfg, dx, dy, dz)] placed by exact translation, all fixed."""
    import win32com.client
    tpl = app.GetUserPreferenceStringValue(9)
    asm = app.NewDocument(tpl, 0, 0, 0); asm.Extension.SetUserPreferenceInteger(47, 0, 0)
    mu = app.GetMathUtility; o = mu._oleobj_; did = o.GetIDsOfNames("CreateTransform")
    for m, cfg, dx, dy, dz in mods:
        c = asm.AddComponent5(PROJ + r"\Modules\%s.SLDASM" % m, 0, "", True, cfg, 0, 0, 0)
        arr = VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, [1,0,0, 0,1,0, 0,0,1, dx / 1000, dy / 1000, dz / 1000, 1, 0,0,0])
        c.Transform2 = win32com.client.Dispatch(o.Invoke(did, 0, pythoncom.DISPATCH_METHOD, True, arr))
    asm.ForceRebuild3(False); asm.ClearSelection2(True)
    for c in asm.GetComponents(True): c.Select4(True, nul, False)
    asm.FixComponent(); asm.ClearSelection2(True)
    e, w = L(), L(); ok = asm.Extension.SaveAs(path, 0, 1, nul, e, w)
    return ok
def cut_line(drw, v, p1, p2, label, at, opts=1, depth=0.0):
    a, b = model_to_sheet(v, p1), model_to_sheet(v, p2)
    sm = drw.SketchManager; drw.ActivateView(v.GetName2); drw.ClearSelection2(True)
    s1, s2 = to_sketch(v, *a), to_sketch(v, *b)
    ln = sm.CreateLine(s1[0], s1[1], 0, s2[0], s2[1], 0); drw.ClearSelection2(True); ln.Select4(False, nul)
    sv = drw.CreateSectionViewAt5(at[0] / 1000, at[1] / 1000, 0, label, opts, VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_DISPATCH, []), depth / 1000)
    drw.ClearSelection2(True); drw.EditRebuild3; return sv
def detail(drw, v, centre_model, r_model_mm, at, scale, label="C"):
    cx, cy = model_to_sheet(v, centre_model)
    sm = drw.SketchManager; drw.ActivateView(v.GetName2); drw.ClearSelection2(True)
    s0 = to_sketch(v, cx, cy)
    ci = sm.CreateCircle(s0[0], s0[1], 0, s0[0] + r_model_mm / 1000, s0[1], 0); drw.ClearSelection2(True); ci.Select4(False, nul)
    dv = drw.CreateDetailViewAt4(at[0] / 1000, at[1] / 1000, 0, 0, scale, 1, label, 1, True, False, False, 5)
    drw.ClearSelection2(True); drw.EditRebuild3; return dv

def hide_except(v, keep):
    hid = []
    def has_keep(dc):
        c = dc.Component; nm = c.Name2 if c is not None else ""
        if any(k.lower() in nm.split("/")[-1].lower() for k in keep): return True
        return any(has_keep(ch) for ch in list(dc.GetChildren or []))
    def walk(dc):
        for ch in list(dc.GetChildren or []):
            if has_keep(ch):
                c = ch.Component
                if not any(k.lower() in c.Name2.split("/")[-1].lower() for k in keep): walk(ch)
            else:
                ch.Visible = False; hid.append(ch.Component.Name2 if ch.Component is not None else "?")
    walk(v.RootDrawingComponent); return len(hid)

def make_parts_asm(path, src_asm_path, keep):
    import win32com.client
    src = app.GetOpenDocumentByName(src_asm_path)
    tpl = app.GetUserPreferenceStringValue(9)
    asm = app.NewDocument(tpl, 0, 0, 0); asm.Extension.SetUserPreferenceInteger(47, 0, 0)
    mu = app.GetMathUtility; o = mu._oleobj_; did = o.GetIDsOfNames("CreateTransform")
    added = []
    for c in (src.GetComponents(False) or ()):
        leaf = c.Name2.split("/")[-1].rsplit("-", 1)[0]
        if leaf not in keep: continue
        a = list(c.Transform2.ArrayData)
        nc = asm.AddComponent5(c.GetPathName, 0, "", True, c.ReferencedConfiguration, 0, 0, 0)
        nc.Transform2 = win32com.client.Dispatch(o.Invoke(did, 0, pythoncom.DISPATCH_METHOD, True, VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, a)))
        added.append(leaf)
    asm.ForceRebuild3(False); asm.ClearSelection2(True)
    for c in asm.GetComponents(True): c.Select4(True, nul, False)
    asm.FixComponent(); asm.ClearSelection2(True)
    e, w = L(), L(); asm.Extension.SaveAs(path, 0, 1, nul, e, w)
    return added
def upright(v, p_lo, p_hi):
    """rotate view v so that model direction p_lo -> p_hi points up on the sheet"""
    a, b = model_to_sheet(v, p_lo), model_to_sheet(v, p_hi)
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); cur = v.Angle
    final = ang + cur
    v.Angle = cur + (math.pi / 2 - final)

def find_note(drw, prefix):
    for v in [drw.GetFirstView] + views(drw):
        for n in list(v.GetNotes or []):
            if n.GetText.strip().startswith(prefix): return n
def move_note(drw, prefix, x, y):
    n = find_note(drw, prefix)
    if n is not None: n.GetAnnotation.SetPosition2(x / 1000, y / 1000, 0); return True
    return False

def free_note(drw, text, cands):
    """insert a sheet note at the first candidate top-left point (mm) where it collides with nothing."""
    n = sheet_note(drw, text, cands[0][0], cands[0][1])
    if n is None: return None
    me = n.GetName
    for (x, y) in cands:
        n.GetAnnotation.SetPosition2(x / 1000, y / 1000, 0)
        b = box_note(n)
        if b is None: continue
        if b[0] < SHEET_BOX[0] or b[2] > SHEET_BOX[2] or b[1] < SHEET_BOX[1] or b[3] > SHEET_BOX[3] - 1: continue
        if overlap(b, TITLE_BOX): continue
        clash = False
        for kind, nm, bb in items(drw):
            if kind == "note" and nm.startswith(text[:20].strip()[:20]): continue
            if overlap(b, bb): clash = True; break
        if not clash: return n
    return n
def label_view(drw, v, text):
    o = outline(v)
    return free_note(drw, text, [(o[0], o[3] + 5), (o[0], o[3] + 12), (o[0], o[1] - 1), (o[0], o[1] - 9), (o[2] + 3, o[3]), (o[0] - 40, o[3])])

STD_ISO = [1.0, 0.5, 0.4, 0.25, 0.2, 0.125, 0.1]
def snap_scale(s):
    for x in STD_ISO:
        if x <= s + 1e-6: return x
    return STD_ISO[-1]
def comp_item(c, by_pn):
    segs = [s.rsplit("-", 1)[0] for s in c.Name2.split("/")]
    for s in reversed(segs):
        if s in by_pn: return by_pn[s]
    try: cfg = c.ReferencedConfiguration
    except Exception: cfg = ""
    if cfg in by_pn: return by_pn[cfg]
    try: stem = os.path.splitext(os.path.basename(c.GetPathName))[0]
    except Exception: stem = ""
    for p_, i_ in by_pn.items():
        if p_ and stem.startswith(p_): return i_
    return None
def spread(vals, lo, hi, gap):
    """keep order, push apart to >= gap, fit into [lo, hi]"""
    if not vals: return []
    v = sorted(vals); out = [max(lo, v[0])]
    for x in v[1:]: out.append(max(x, out[-1] + gap))
    over = out[-1] - hi
    if over > 0:
        out = [x - over for x in out]
        for i in range(len(out) - 2, -1, -1): out[i] = min(out[i], out[i + 1] - gap)
    return out
def balloon_view2(drw, v, bom, want=None, sides=("L", "R", "T", "B"), gap=11.0, off=14.0):
    items_ = bom_items(bom); by_pn = {pn: it for it, pn in items_.items()}
    have = set(t for _, t in balloon_texts(v)); made = 0
    for c in list(v.GetVisibleComponents or []):
        it = comp_item(c, by_pn)
        if it is None or it in have or (want is not None and it not in want): continue
        es = list(v.GetVisibleEntities2(c, 1) or [])
        if not es: continue
        # pick the longest-looking edge: the middle of the list is arbitrary; prefer edges whose curve is a line
        drw.ClearSelection2(True); v.SelectEntity(best_edge(v, es[:400]), False)
        bo = drw.Extension.CreateBalloonOptions; bo.Style = 1; bo.Size = 2; bo.UpperTextContent = 1; bo.ShowQuantity = False
        n = drw.Extension.InsertBOMBalloon2(bo); drw.ClearSelection2(True)
        if n is None: continue
        have.add(it); made += 1
    o = outline(v); cx, cy = (o[0] + o[2]) / 2, (o[1] + o[3]) / 2; hw, hh = (o[2] - o[0]) / 2 or 1, (o[3] - o[1]) / 2 or 1
    groups = {s: [] for s in "LRTB"}
    for n in [x for x, _ in balloon_texts(v)]:
        a = n.GetAnnotation
        try: lp = list(a.GetLeaderPointsAtIndex(0)); ax, ay = lp[-3] * 1000, lp[-2] * 1000
        except Exception: p = list(a.GetPosition); ax, ay = p[0] * 1000, p[1] * 1000
        dx, dy = (ax - cx) / hw, (ay - cy) / hh
        if abs(dx) >= abs(dy): s = "R" if dx > 0 else "L"
        else: s = "T" if dy > 0 else "B"
        if s not in sides: s = ("R" if dx > 0 else "L") if ("L" in sides and "R" in sides) else sides[0]
        groups[s].append((n, ax, ay))
    for s, g in groups.items():
        if not g: continue
        if s in "LR":
            ys = spread([p[2] for p in g], max(o[1] - 4, 14), min(o[3] + 4, 280), gap); g = sorted(g, key=lambda p: p[2])
            x = o[0] - off if s == "L" else o[2] + off
            for (n, ax, ay), y in zip(g, ys): n.GetAnnotation.SetPosition2(x / 1000, y / 1000, 0)
        else:
            xs = spread([p[1] for p in g], o[0], o[2], gap + 1); g = sorted(g, key=lambda p: p[1])
            y = o[3] + off if s == "T" else o[1] - off
            for (n, ax, ay), x in zip(g, xs): n.GetAnnotation.SetPosition2(x / 1000, y / 1000, 0)
    return made

HATCH = [(45, 1.0), (135, 1.0), (45, 2.0), (135, 2.0), (0, 1.5), (90, 1.5), (30, 1.2), (150, 1.2)]
def vary_hatch(v):
    keys = {}; n = 0
    for h in list(v.GetFaceHatches or []):
        try:
            b = h.Face.GetBody; bb = tuple(round(x * 1e4) for x in list(b.GetBodyBox))
        except Exception: bb = n
        if bb not in keys: keys[bb] = len(keys)
        a, s = HATCH[keys[bb] % len(HATCH)]
        try: h.UseMaterialHatch = False; h.Pattern = "ANSI31 (Iron BrickStone)"
        except Exception: pass
        try: h.Angle = math.radians(a); h.Scale2 = s
        except Exception: pass
        n += 1
    return len(keys)
NOSECT = ("Shaft", "Axle", "Pin", "Bearing", "SHCS", "Screw", "94459A775", "5972K", "AM-M3", "Nut", "6261K")
def exclude_from_section(sec, model_doc):
    comps = [c for c in (model_doc.GetComponents(False) or ()) if any(k.lower() in c.Name2.split("/")[-1].lower() for k in NOSECT)]
    if not comps: return 0
    try:
        s = sec.GetSection; o = s._oleobj_; did = o.GetIDsOfNames("SetExcludedComponents")
        o.Invoke(did, 0, pythoncom.DISPATCH_METHOD, True, VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_DISPATCH, comps))
        return len(comps)
    except Exception as e: return "ERR " + str(e)[:80]
def add_material_col(bom):
    try:
        bom.InsertColumn2(3, 2, "MATERIAL", 0)
        o = bom._oleobj_; did = o.GetIDsOfNames("SetColumnCustomProperty")
        o.Invoke(did, 0, pythoncom.DISPATCH_METHOD, True, 3, "Material")
        return True
    except Exception: return False
def best_edge(v, es):
    best, bl = None, -1
    for e in es:
        try:
            cu = e.GetCurve
            if cu.IsCircle: l = 2 * math.pi * list(cu.CircleParams)[6]
            else:
                p = list(e.GetCurveParams2); l = math.dist(p[0:3], p[3:6])
        except Exception: l = 0
        if l > bl: best, bl = e, l
    return best or es[len(es) // 2]

def comp_centre(asm_doc, name_prefix):
    for c in (asm_doc.GetComponents(True) or ()):
        if c.Name2.startswith(name_prefix):
            b = list(c.GetBox(False, False)); return tuple((b[i] + b[i + 3]) / 2 * 1000 for i in range(3))
def top_bom(drw, view, cfgs, cfg, x_right=408, widths=(0.010, 0.032, 0.080, 0.022, 0.010)):
    bom = bom_on(drw, view, x_right, 134, 2, cfgs, cfg, 2)
    add_material_col(bom); style_bom(drw, bom, widths=widths)
    th = tbl_size(bom)[1]; move_table(bom, x_right, 66 + th + 1); drw.EditRebuild3
    return bom, 66 + th + 1

PART_SCALES = [(4,1),(3,1),(2,1),(1.5,1),(1,1),(1,1.5),(1,2),(1,2.5),(1,3),(1,4),(1,5),(1,8),(1,10)]
def all_dims(drw):
    out = []
    for v in views(drw):
        for dd in list(v.GetDisplayDimensions or []): out.append((v, dd))
    return out
def arrange_dims(drw):
    drw.ClearSelection2(True); k = 0
    for v, dd in all_dims(drw):
        try:
            if drw.Extension.SelectByID2(dd.GetNameForSelection, "DIMENSION", 0, 0, 0, True, 0, nul, 0): k += 1
        except Exception: pass
    if k:
        try: drw.Extension.AlignDimensions(0, 0.002)
        except Exception: pass
    drw.ClearSelection2(True); return k
def full_circles(v):
    out = []
    for e in list(v.GetVisibleEntities2(nul, 1) or []):
        cu = e.GetCurve
        if cu is None or not cu.IsCircle: continue
        try:
            sp = list(e.GetCurveParams2)
            closed = math.dist(sp[0:3], sp[3:6]) < 1e-7
        except Exception: closed = False
        if closed: out.append((e, list(cu.CircleParams)[6] * 1000))
    return out
def dia_dims(drw, v, max_n=3):
    cs = sorted(full_circles(v), key=lambda c: -c[1])
    seen, made = [], []
    for e, r in cs:
        if any(abs(r - s) < 0.05 for s in seen): continue
        seen.append(r)
        if len(made) >= max_n: break
        o = outline(v)
        d = dim_ents(drw, v, [e], o[2] + 6 + 7 * len(made), o[3] + 4 - 7 * len(made))
        if d is not None: made.append(round(dval(d), 2))
    if cs and len(made) < max_n:
        e, r = cs[-1]
        if all(abs(r * 2 - m) > 0.05 for m in made):
            o = outline(v); d = dim_ents(drw, v, [e], o[0] - 10, o[1] - 6)
            if d is not None: made.append(round(dval(d), 2))
    return made
def part_sheet(name, part, title, partno, data_rows=None, notes=None, material=None, import_dims=True, gear_keep=None):
    drw = app.NewDocument(TPL, 0, 0, 0); prep(drw)
    log = {}
    drw.Create3rdAngleViews2(part); drw.EditRebuild3
    vs_ = views(drw)
    front = next((v for v in vs_ if v.Type == 7), vs_[0]); others = [v for v in vs_ if v is not front]
    drw.GetCurrentSheet.SetScale(1, 1, False, False)
    for v in vs_: v.UseSheetScale = True
    drw.EditRebuild3
    fo = outline(front)
    top_ = max(others, key=lambda v: outline(v)[1]) if others else None
    right = next((v for v in others if v is not top_), None)
    fw, fh = fo[2] - fo[0], fo[3] - fo[1]
    tw_h = (outline(top_)[3] - outline(top_)[1]) if top_ else 0
    rw_w = (outline(right)[2] - outline(right)[0]) if right else 0
    W_ = 250 if data_rows else 360; H_ = 195
    n, d = PART_SCALES[-1]
    for nn, dd in PART_SCALES:
        s = nn / dd
        if (fw + rw_w) * s + 30 <= W_ and (fh + tw_h) * s + 30 <= H_: n, d = nn, dd; break
    drw.GetCurrentSheet.SetScale(n, d, False, False); drw.EditRebuild3
    s = n / d; fw, fh = fw * s, fh * s; tw_h *= s; rw_w *= s
    x0, y0 = 28, 82
    place(front, x0 + fw / 2, y0 + fh / 2); drw.EditRebuild3
    if top_: place(top_, x0 + fw / 2, y0 + fh + 22 + tw_h / 2)
    if right: place(right, x0 + fw + 22 + rw_w / 2, y0 + fh / 2)
    drw.EditRebuild3
    log["scale"] = [n, d]
    iso = model_view(drw, part, "*Isometric", 350, 245); iso.UseSheetScale = False; iso.ScaleDecimal = s; drw.EditRebuild3
    oi = outline(iso); k = min(100 / max(oi[2]-oi[0], 1), 70 / max(oi[3]-oi[1], 1), 1.0)
    iso.ScaleDecimal = s * k if k < 1 else s; drw.EditRebuild3; place(iso, 352, 243); drw.EditRebuild3
    if import_dims:
        try:
            anns = drw.InsertModelAnnotations3(0, 32768, True, False, False, False); log["imported"] = len(anns or [])
        except Exception as e: log["imported"] = "ERR " + str(e)[:80]
    log["dia"] = []
    for v in [front] + others:
        if len(full_circles(v)) >= 1: log["dia"] = dia_dims(drw, v); break
    log["deleted"] = clean_dims(drw, gear=bool(gear_keep), keep_vals=gear_keep or ())
    log["arranged"] = arrange_dims(drw)
    if data_rows:
        t = data_table(drw, 296, 200, data_rows, (52, 60)); log["tbl"] = tbl_size(t)
        ty = 200 - tbl_size(t)[1] - 4
    else: ty = 200
    title_block(drw, title, partno, material=material or "SEE NOTES")
    for v, lab in ((front, "FRONT"), (top_, "TOP"), (right, "RIGHT")):
        if v is not None: label_view(drw, v, lab)
    label_view(drw, iso, "ISOMETRIC")
    if notes:
        free_note(drw, wrap(notes, 52 if data_rows else 80), [(296, ty), (12, 60), (12, 50)] if data_rows else [(12, 60), (12, 50), (240, 150)])
    drw.ForceRebuild3(False)
    log["fin"] = finish(drw, name)["coll"]
    return log

def del_dims(drw, dds):
    drw.ClearSelection2(True); k = 0
    for v, dd in dds:
        try:
            if drw.Extension.SelectByID2(dd.GetNameForSelection, "DIMENSION", 0, 0, 0, True, 0, nul, 0): k += 1
        except Exception: pass
    if k: drw.EditDelete()
    drw.ClearSelection2(True); return k
TOOTH_TYPES = (5, 3)
def clean_dims(drw, gear=False, keep_vals=()):
    seen = set(); kill = []
    for v, dd in all_dims(drw):
        try: val = round(dd.GetDimension2(0).SystemValue * 1000, 2)
        except Exception: continue
        try: ty = dd.Type2
        except Exception: ty = -1
        if gear and ty in TOOTH_TYPES: kill.append((v, dd)); continue
        if val < 0.2: kill.append((v, dd)); continue
        if val in seen: kill.append((v, dd)); continue
        seen.add(val)
    return del_dims(drw, kill)

def view_lines(v):
    f = lambda p: model_to_sheet(v, [x * 1000 for x in p])
    out = []
    for e in list(v.GetVisibleEntities2(nul, 1) or []):
        cu = e.GetCurve
        if cu is None or not cu.IsLine: continue
        p = list(e.GetCurveParams2); a = f(p[0:3]); b = f(p[3:6])
        out.append((e, a, b))
    return out
def overall_dims(drw, v, existing, horiz=True, vert=True):
    ls = view_lines(v); o = outline(v); made = []
    vl = [l for l in ls if abs(l[1][0] - l[2][0]) < 0.05 and abs(l[1][1] - l[2][1]) > 0.5]
    hl = [l for l in ls if abs(l[1][1] - l[2][1]) < 0.05 and abs(l[1][0] - l[2][0]) > 0.5]
    if horiz and len(vl) >= 2:
        a = min(vl, key=lambda l: l[1][0]); b = max(vl, key=lambda l: l[1][0])
        if b[1][0] - a[1][0] > 1:
            d = dim_ents(drw, v, [a[0], b[0]], (o[0] + o[2]) / 2, o[1] - 9)
            if d is not None:
                val = dval(d)
                if any(abs(val - x) < 0.02 for x in existing): del_dims(drw, [(v, d)])
                else: made.append(val); existing.append(val)
    if vert and len(hl) >= 2:
        a = min(hl, key=lambda l: l[1][1]); b = max(hl, key=lambda l: l[1][1])
        if b[1][1] - a[1][1] > 1:
            d = dim_ents(drw, v, [a[0], b[0]], o[0] - 10, (o[1] + o[3]) / 2)
            if d is not None:
                val = dval(d)
                if any(abs(val - x) < 0.02 for x in existing): del_dims(drw, [(v, d)])
                else: made.append(val); existing.append(val)
    return made
def drop_bad_dims(drw):
    kill = []
    for v, dd in all_dims(drw):
        try: p = list(dd.GetAnnotation.GetPosition); x, y = p[0] * 1000, p[1] * 1000
        except Exception: continue
        if x < 12 or x > 406 or y < 12 or y > 285 or (232 < x < 414 and y < 66): kill.append((v, dd))
    return del_dims(drw, kill)
def part_sheet2(name, part, title, partno, data_rows=None, notes=None, material=None, gear=False):
    drw = app.NewDocument(TPL, 0, 0, 0); prep(drw)
    log = {}
    front = model_view(drw, part, "*Front", 80, 120)
    drw.GetCurrentSheet.SetScale(1, 1, False, False); front.UseSheetScale = True; drw.EditRebuild3
    top_ = unfold(drw, front, 80, 230); right = unfold(drw, front, 200, 120); drw.EditRebuild3
    fo, to_, ro = outline(front), outline(top_), outline(right)
    fw, fh = fo[2] - fo[0], fo[3] - fo[1]; th_ = to_[3] - to_[1]; rw = ro[2] - ro[0]
    W_ = 250 if data_rows else 360; H_ = 190
    n, d = PART_SCALES[-1]
    for nn, dd in PART_SCALES:
        s = nn / dd
        if (fw + rw) * s + 40 <= W_ and (fh + th_) * s + 40 <= H_: n, d = nn, dd; break
    drw.GetCurrentSheet.SetScale(n, d, False, False); drw.EditRebuild3
    fo, to_, ro = outline(front), outline(top_), outline(right)
    fw, fh = fo[2] - fo[0], fo[3] - fo[1]; th_ = to_[3] - to_[1]; rw = ro[2] - ro[0]
    x0, y0 = 32, 84
    place(front, x0 + fw / 2, y0 + fh / 2); drw.EditRebuild3
    place(top_, x0 + fw / 2, y0 + fh + 26 + th_ / 2); place(right, x0 + fw + 30 + rw / 2, y0 + fh / 2); drw.EditRebuild3
    log["scale"] = [n, d]; s = n / d
    iso = model_view(drw, part, "*Isometric", 350, 245); iso.UseSheetScale = False; iso.ScaleDecimal = s; drw.EditRebuild3
    oi = outline(iso); k = min(100 / max(oi[2]-oi[0], 1), 70 / max(oi[3]-oi[1], 1), 1.0)
    if k < 1: iso.ScaleDecimal = s * k; drw.EditRebuild3
    place(iso, 352, 243); drw.EditRebuild3
    try: anns = drw.InsertModelAnnotations3(0, 32768, True, False, False, False); log["imported"] = len(anns or [])
    except Exception as e: log["imported"] = "ERR " + str(e)[:80]
    for v in (front, right, top_):
        if full_circles(v): log["dia"] = dia_dims(drw, v); break
    log["deleted"] = clean_dims(drw, gear=gear)
    existing = []
    for v_, dd in all_dims(drw):
        try: existing.append(dval(dd))
        except Exception: pass
    log["overall"] = overall_dims(drw, front, existing) + overall_dims(drw, right, existing, vert=False)
    log["arranged"] = arrange_dims(drw)
    log["dropped"] = drop_bad_dims(drw)
    ty = 200
    if data_rows:
        t = data_table(drw, 296, 200, data_rows, (50, 62)); ty = 200 - tbl_size(t)[1] - 4
    title_block(drw, title, partno, material=material or "SEE NOTES")
    for v, lab in ((front, "FRONT"), (top_, "TOP"), (right, "RIGHT")): label_view(drw, v, lab)
    label_view(drw, iso, "ISOMETRIC")
    if notes: free_note(drw, wrap(notes, 50), [(290, ty), (290, 150), (12, 60), (12, 50)])
    drw.ForceRebuild3(False)
    log["fin"] = finish(drw, name)["coll"]
    return log

def sheet_sketch_on(drw):
    try: drw.ActivateSheet(drw.GetCurrentSheet.GetName)
    except Exception: pass
    drw.EditSheet; drw.ClearSelection2(True); return drw.SketchManager
def s_line(sm, x1, y1, x2, y2): return sm.CreateLine(x1 / 1000, y1 / 1000, 0, x2 / 1000, y2 / 1000, 0)
def s_rect(sm, x1, y1, x2, y2): return sm.CreateCornerRectangle(x1 / 1000, y1 / 1000, 0, x2 / 1000, y2 / 1000, 0)
def table_sheet(name, title, partno, rows, widths, notes=None, x=14, y=272, material="N/A", ch=0.0025, rowh=0.0052):
    drw = app.NewDocument(TPL, 0, 0, 0); prep(drw)
    t = data_table(drw, x, y, rows, widths, ch=ch, rowh=rowh); tw, th = tbl_size(t)
    title_block(drw, title, partno, material=material)
    if notes: free_note(drw, wrap(notes, 82), [(14, y - th - 6), (14, 60), (14, 50)])
    return drw, (x, y - th, x + tw, y)

def asm_config_of(part_path):
    top = app.GetOpenDocumentByName(PROJ + r"\v2 Chassis Modular.SLDASM")
    for c in (top.GetComponents(False) or ()):
        try:
            if c.GetPathName.lower() == part_path.lower(): return c.ReferencedConfiguration
        except Exception: pass
    return None
def origin_on_part(part_path):
    d = app.GetOpenDocumentByName(part_path)
    if d is None: return True
    try:
        b = [x * 1000 for x in d.GetPartBox(True)]
        return all(b[i] - 3 <= 0 <= b[i + 3] + 3 for i in range(3))
    except Exception: return True
def hole_callouts(drw, v, max_groups=5):
    cs = full_circles(v); groups = {}
    for e, r in cs:
        k = round(r * 2, 2)
        groups.setdefault(k, []).append(e)
    made = []; o = outline(v)
    for i, (dia, es) in enumerate(sorted(groups.items(), key=lambda kv: -kv[0])[:max_groups]):
        d = dim_ents(drw, v, [es[0]], o[2] + 8 + 4 * i, o[3] - 6 - 8 * i)
        if d is None: continue
        if len(es) > 1:
            try: d.SetText(1, "%dX " % len(es))
            except Exception: pass
        made.append((dia, len(es)))
    return made
def joint_width_dims(drw, v, widths=(3.85, 3.87, 4.0)):
    ls = view_lines(v); made = []
    for i, a in enumerate(ls):
        for b in ls[i + 1:]:
            (ax1, ay1), (ax2, ay2) = a[1], a[2]; (bx1, by1), (bx2, by2) = b[1], b[2]
            va, vb = (ax2 - ax1, ay2 - ay1), (bx2 - bx1, by2 - by1)
            la, lb = math.hypot(*va), math.hypot(*vb)
            if la < 0.3 or lb < 0.3: continue
            if abs(va[0] * vb[1] - va[1] * vb[0]) / (la * lb) > 0.01: continue
            nx, ny = -va[1] / la, va[0] / la
            dist = abs((bx1 - ax1) * nx + (by1 - ay1) * ny) / v.ScaleDecimal
            if any(abs(dist - w) < 0.015 for w in widths):
                o = outline(v); d = dim_ents(drw, v, [a[0], b[0]], (ax1 + bx1) / 2 + 10, o[3] + 6)
                if d is not None: made.append(round(dval(d), 2)); return made
    return made
def prune_dims(drw, passes=2):
    total = 0
    for _ in range(passes):
        kill = {}; dims = {}
        for v, dd in all_dims(drw):
            try: p = list(dd.GetAnnotation.GetPosition)
            except Exception: continue
            dims[dd.GetNameForSelection] = (v, dd, (p[0] * 1000 - 6, p[1] * 1000 - 2, p[0] * 1000 + 6, p[1] * 1000 + 2))
        vo = {v.GetName2: outline(v) for v in views(drw)}
        names = list(dims.keys())
        for i, n1 in enumerate(names):
            v1, d1, b1 = dims[n1]
            if b1[0] < 12 or b1[2] > 406 or b1[1] < 12 or b1[3] > 285 or overlap(b1, TITLE_BOX): kill[n1] = (v1, d1); continue
            for vn, o in vo.items():
                if vn != v1.GetName2 and overlap(b1, o): kill[n1] = (v1, d1)
            for n2 in names[i + 1:]:
                if n2 in kill: continue
                if overlap(b1, dims[n2][2], pad=0): kill[n2] = dims[n2][:2]
        if not kill: break
        total += del_dims(drw, list(kill.values()))
    return total
def part_sheet3(name, part, title, partno, data_rows=None, notes=None, material=None, gear=False):
    drw = app.NewDocument(TPL, 0, 0, 0); prep(drw)
    log = {}; cfg = asm_config_of(part)
    front = model_view(drw, part, "*Front", 80, 120, cfg=cfg)
    drw.GetCurrentSheet.SetScale(1, 1, False, False); front.UseSheetScale = True; drw.EditRebuild3
    top_ = unfold(drw, front, 80, 230); right = unfold(drw, front, 200, 120)
    for v in (top_, right):
        if cfg: v.ReferencedConfiguration = cfg
    drw.EditRebuild3
    fo, to_, ro = outline(front), outline(top_), outline(right)
    # round parts: top and right views are the same; drop the right view
    if abs((to_[2]-to_[0]) - (ro[3]-ro[1])) < 0.5 and abs((to_[3]-to_[1]) - (ro[2]-ro[0])) < 0.5 and abs((fo[2]-fo[0]) - (fo[3]-fo[1])) < 0.5:
        drw.ClearSelection2(True); drw.Extension.SelectByID2(right.GetName2, "DRAWINGVIEW", 0, 0, 0, False, 0, nul, 0); drw.EditDelete(); right = None
    fw, fh = fo[2] - fo[0], fo[3] - fo[1]; th_ = to_[3] - to_[1]; rw = (ro[2] - ro[0]) if right else 0
    W_ = 250; H_ = 190
    n, d = PART_SCALES[-1]
    for nn, dd in PART_SCALES:
        s = nn / dd
        if (fw + rw) * s + 45 <= W_ and (fh + th_) * s + 45 <= H_: n, d = nn, dd; break
    drw.GetCurrentSheet.SetScale(n, d, False, False); drw.EditRebuild3
    fo, to_ = outline(front), outline(top_); ro = outline(right) if right else None
    fw, fh = fo[2] - fo[0], fo[3] - fo[1]; th_ = to_[3] - to_[1]; rw = (ro[2] - ro[0]) if ro else 0
    x0, y0 = 36, 86
    place(front, x0 + fw / 2, y0 + fh / 2); drw.EditRebuild3
    place(top_, x0 + fw / 2, y0 + fh + 30 + th_ / 2)
    if right: place(right, x0 + fw + 34 + rw / 2, y0 + fh / 2)
    drw.EditRebuild3
    log["scale"] = [n, d]; log["cfg"] = cfg; s = n / d
    iso = model_view(drw, part, "*Isometric", 350, 245, cfg=cfg); iso.UseSheetScale = False; iso.ScaleDecimal = s; drw.EditRebuild3
    oi = outline(iso); k = min(100 / max(oi[2]-oi[0], 1), 70 / max(oi[3]-oi[1], 1), 1.0)
    if k < 1: iso.ScaleDecimal = s * k; drw.EditRebuild3
    place(iso, 352, 243); drw.EditRebuild3
    imp = (not gear) and origin_on_part2(part); log["import"] = imp
    if imp:
        try: anns = drw.InsertModelAnnotations3(0, 32768, True, False, False, False); log["imported"] = len(anns or [])
        except Exception as e: log["imported"] = "ERR " + str(e)[:80]
        clean_dims(drw, gear=False)
    vlist = [v for v in (front, top_, right) if v is not None]
    face = max(vlist, key=lambda v: len(full_circles(v)))
    log["holes"] = hole_callouts2(drw, face)
    existing = []
    for v_, dd in all_dims(drw):
        try: existing.append(dval(dd))
        except Exception: pass
    log["overall"] = overall_dims(drw, front, existing) + (overall_dims(drw, right, existing, vert=False) if right else overall_dims(drw, top_, existing, horiz=False))
    for v in (top_, right):
        if v is not None: log["overall"] += edge_on_length(drw, v, existing)
    for v in vlist:
        jw = joint_width_dims(drw, v)
        if jw: log["joint"] = jw; break
    log["arranged"] = arrange_dims(drw)
    log["pruned"] = prune_dims(drw)
    ty = 200
    if data_rows:
        t = data_table(drw, 290, 200, data_rows, (48, 64)); ty = 200 - tbl_size(t)[1] - 4
    title_block(drw, title, partno, material=material or "PETG")
    for v, lab in ((front, "FRONT"), (top_, "TOP"), (right, "RIGHT")):
        if v is not None: label_view(drw, v, lab)
    label_view(drw, iso, "ISOMETRIC")
    if notes: free_note(drw, wrap(notes, 50), [(296, ty), (296, 150), (12, 60), (12, 50)])
    drw.ForceRebuild3(False)
    log["fin"] = finish(drw, name)["coll"]
    return log

def dedupe_balloons(drw):
    seen = set(); kill = []
    for v in views(drw):
        for n, t in balloon_texts(v):
            if t in seen: kill.append((v, n))
            else: seen.add(t)
    if not kill: return 0
    drw.ClearSelection2(True)
    for v, n in kill: drw.Extension.SelectByID2(n.GetName + "@" + v.GetName2, "NOTE", 0, 0, 0, True, 0, nul, 0)
    drw.EditDelete(); drw.ClearSelection2(True); return len(kill)

def origin_on_part2(part_path):
    d = app.GetOpenDocumentByName(part_path)
    if d is None: return False
    try:
        bs = list(d.GetBodies2(0, True) or [])
        if not bs: return False
        bb = [list(b.GetBodyBox) for b in bs]
        lo = [min(x[i] for x in bb) * 1000 for i in range(3)]; hi = [max(x[i + 3] for x in bb) * 1000 for i in range(3)]
        return all(lo[i] - 3 <= 0 <= hi[i] + 3 for i in range(3))
    except Exception: return False
def hole_callouts2(drw, v, max_groups=5):
    f = lambda p: model_to_sheet(v, [x * 1000 for x in p])
    groups = {}
    for e, r in full_circles(v):
        cp = list(e.GetCurve.CircleParams); c = f(cp[0:3])
        k = round(r * 2, 2); g = groups.setdefault(k, {"e": e, "centres": []})
        if all(math.dist(c, c2) > 0.3 for c2 in g["centres"]): g["centres"].append(c)
    made = []; o = outline(v)
    for i, (dia, g) in enumerate(sorted(groups.items(), key=lambda kv: -kv[0])[:max_groups]):
        d = dim_ents(drw, v, [g["e"]], o[2] + 8 + 4 * i, o[3] - 6 - 8 * i)
        if d is None: continue
        n = len(g["centres"])
        try: d.SetText(1, ("%dX <MOD-DIAM>" % n) if n > 1 else "<MOD-DIAM>")
        except Exception: pass
        made.append((dia, n))
    return made
def edge_on_length(drw, v, existing):
    """distance between the two extreme end circles seen edge-on (face width / length of round parts)"""
    f = lambda p: model_to_sheet(v, [x * 1000 for x in p])
    cs = []
    for e in list(v.GetVisibleEntities2(nul, 1) or []):
        cu = e.GetCurve
        if cu is None or not cu.IsCircle: continue
        cp = list(cu.CircleParams); c = f(cp[0:3]); ax = cp[3:6]
        cs.append((e, c))
    if len(cs) < 2: return []
    o = outline(v); horiz = (o[2] - o[0]) > (o[3] - o[1])
    key = (lambda t: t[1][0]) if horiz else (lambda t: t[1][1])
    a, b = min(cs, key=key), max(cs, key=key)
    if abs(key(b) - key(a)) < 1: return []
    d = dim_ents(drw, v, [a[0], b[0]], ((o[0] + o[2]) / 2, o[1] - 8)[0] if horiz else o[2] + 10, (o[1] - 8) if horiz else (o[1] + o[3]) / 2)
    if d is None: return []
    val = dval(d)
    if any(abs(val - x) < 0.02 for x in existing): del_dims(drw, [(v, d)]); return []
    existing.append(val); return [val]
