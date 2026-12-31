"""Read-only Windows audit of TechRobot source libraries and Altium builds."""
import sys, os, re, csv, io, struct, zlib, ctypes as c
from pathlib import Path
from collections import defaultdict
if not __debug__:
    sys.exit('Run without -O so validation checks remain enabled.')
os.chdir(Path(__file__).resolve().parents[1])
P = c.c_void_p

def call(p, i, *a):
    f = c.WINFUNCTYPE(c.HRESULT, P, *[type(x) for x in a])(c.cast(p, c.POINTER(c.POINTER(P)))[0][i])
    f(p, *a)

def openfile(name):
    p = P()
    c.OleDLL('ole32').StgOpenStorage(name, None, 16, None, 0, c.byref(p))
    return p
I = c.c_int
W = c.c_wchar_p

def child(p, name, folder=False):
    q = P()
    call(p, 6 if folder else 4, W(name), P(), I(16), *([P()] if folder else []), I(0), c.pointer(q))
    return q

def stream(p, key, size):
    s = child(p, key)
    b = c.create_string_buffer(size)
    n = I()
    call(s, 3, c.cast(b, P), I(size), c.pointer(n))
    call(s, 2)
    assert n.value < size
    return b.raw[:n.value]

def read(p, key):
    return stream(p, key, 2000000)
rows = list(csv.DictReader(open('LIBRARY_INDEX.csv', encoding='utf8')))
assert len(rows) == len(set((r['design_id'].casefold() for r in rows)))
assert all((r['edition'] in ('Essential', 'Extended') for r in rows))

def blocks(b):
    pos = 0
    while pos < len(b):
        size = int.from_bytes(b[pos:pos + 3], 'little')
        assert 0 < size <= len(b) - pos - 4
        yield (b[pos:pos + 4], b[pos + 4:pos + 4 + size])
        pos += 4 + size

def read_object(storage, name):
    q = child(storage, name[:31], True)
    result = read(q, 'Data')
    call(q, 2)
    return result

def pad_map(b, fp, generated):
    pos = 4 + int.from_bytes(b[:4], 'little')
    layers = []
    outline = []
    pads = []
    while pos < len(b):
        kind = b[pos]
        pos += 1
        assert kind in (1, 2, 3, 4, 5, 6, 11, 12), (fp, kind)
        fields = []
        for _ in range(6 if kind == 2 else 2 if kind == 5 else 1):
            size = int.from_bytes(b[pos:pos + 4], 'little')
            fields.append(b[pos + 4:pos + 4 + size])
            pos += 4 + size
        if kind == 4:
            layers.append(fields[0][0])
            if fields[0][0] == 70:
                outline.append(struct.unpack_from('<4i', fields[0], 13))
        if kind != 2:
            continue
        num = fields[0][1:].decode()
        data = fields[4]
        x, y, w, h, _, _, _, _, drill = struct.unpack_from('<9i', data, 13)
        assert 0 <= drill < min(w, h), (fp, num, w, h, drill)
        assert (data[0] == 74) == (drill > 0), (fp, num)
        pads.append((num, x, y, w, h, drill))
    assert pos == len(b) and pads, fp
    if generated:
        assert layers.count(70) == 4 and 71 in layers, fp
        assert {s[:2] for s in outline} == {s[2:] for s in outline}, fp
        left, right = (min((v[0] for v in outline)), max((v[0] for v in outline)))
        bottom, top = (min((v[1] for v in outline)), max((v[1] for v in outline)))
        for n, x, y, w, h, d in pads:
            assert left <= x - w / 2 and right >= x + w / 2 and (bottom <= y - h / 2) and (top >= y + h / 2), (fp, n)
        if fp not in holes:
            assert b'MODEL.EMBED=TRUE' in b and b'MODEL.3D.DZ=0mil' in b, fp
    return pads
parts = defaultdict(list)
catalog = {}
for r in rows:
    folder = Path(r['folder'])
    assert all((r[k].strip() for k in ('category', 'subcategory', 'value', 'package', 'mounting', 'design_id'))), r
    parts[(folder / r['schlib']).resolve()].append(r)
    catalog[r['design_id']] = r
pinsets = {}
fields = {}
for file, items in parts.items():
    p = openfile(str(file))
    for r in items:
        name = r['design_id']
        b = read_object(p, name)
        pins = []
        for hdr, v in blocks(b):
            if hdr[3]:
                off = 26 + v[12]
                off += 1 + v[off]
                pins.append(v[off + 1:off + 1 + v[off]].decode())
                assert v[14 + v[12]] <= 7, name
        assert len(set(pins)) == len(pins) == int(r['pins']), (name, pins)
        fp = re.search(b'\\|ModelName=([^|]+)', b)[1].decode()
        pinsets[name] = (fp, set(pins))
        fields[name] = {}
        for hdr, v in blocks(b):
            if hdr[3] or not v.startswith(b'|RECORD=41|'):
                continue
            kv = dict((x.split(b'=', 1) for x in v.rstrip(b'\x00').split(b'|') if b'=' in x))
            if b'Name' in kv:
                fields[name][kv[b'Name'].decode('cp1252', 'replace')] = kv.get(b'Text', b'').decode('cp1252', 'replace')
        for k in ('Part Number', 'Status', 'Value', 'Category', 'Package', 'Subcategory', 'Mounting'):
            assert fields[name].get(k), (name, k)
    call(p, 2)
assert len({r['Part Number'].casefold() for r in fields.values()}) == len(rows)
footprints = defaultdict(set)
for name, (fp, pins) in pinsets.items():
    r = catalog[name]
    footprints[(Path(r['folder']) / r['pcblib']).resolve()].add(fp)
holes = {pinsets[r['design_id']][0] for r in rows if r['subcategory'] == 'Mounting Holes'}
layouts = {}
for path, group in footprints.items():
    p = openfile(str(path))
    for fp in group:
        data = read_object(p, fp)
        layouts[fp] = pad_map(data, fp, 'Libraries' in path.parts)
        assert (b'MODELID=' in data) == (fp not in holes), fp
    call(p, 2)
for name, (fp, pins) in pinsets.items():
    assert pins == {x[0] for x in layouts[fp]}, (name, fp, pins, layouts[fp])
    assert (catalog[name]['has_3d_model'] == 'yes') == (fp not in holes), name
for path in Path('Libraries').glob('*/*Pin_Mapping.csv'):
    mapping = defaultdict(list)
    for r in csv.DictReader(path.open(encoding='utf-8-sig')):
        mapping[r['symbol']].append((r['pin'], *(round(float(r[k]) * 10000000.0 / 25.4) for k in ('x_mm', 'y_mm', 'width_mm', 'height_mm', 'hole_mm'))))
        assert pinsets[r['symbol']][0] == r['footprint'], r
    for name, pads in mapping.items():
        actual = layouts[pinsets[name][0]]
        assert len(pads) == len(actual), name
        for a, b in zip(sorted(pads), sorted(actual)):
            assert a[0] == b[0] and all((abs(i - j) < 10 for i, j in zip(a[1:], b[1:]))), (name, a, b)
print('Source:', len(rows), 'symbols,', len(layouts), 'footprints,', sum(map(len, layouts.values())), 'pads')
if '--bom' in sys.argv:
    keys = ['Part Number', 'Status', 'Value', 'Package', 'Category', 'Subcategory', 'Mounting', 'Manufacturer', 'Manufacturer Part Number', 'Datasheet', 'Tolerance', 'Power', 'Voltage', 'BOM Note', 'Layout Note']
    with open('docs/BOM_CATALOG.csv', 'w', encoding='utf-8-sig', newline='') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(['Design ID', 'Edition', 'Footprint'] + keys)
        for name in sorted(catalog):
            writer.writerow([name, catalog[name]['edition'], pinsets[name][0]] + [fields[name].get(k, '') for k in keys])
if '--board' in sys.argv:
    import tempfile, shutil, subprocess
    cli = shutil.which('kicad-cli') or 'C:\\Program Files\\KiCad\\10.0\\bin\\kicad-cli.exe'
    with tempfile.TemporaryDirectory() as tmp:
        board = Path(tmp) / 'TechRobot.kicad_pcb'
        report = board.with_suffix('.json')
        text = ['(kicad_pcb (version 20240108) (generator pcbnew) (general (thickness 1.6)) (layers (0 "F.Cu" signal) (31 "B.Cu" signal) (44 "Edge.Cuts" user)) (setup (pad_to_mask_clearance 0))']
        scale = 25.4 / 10000000.0
        x = y = 5
        row_height = 0
        nets = {(fp, n): j for j, (fp, n) in enumerate(sorted({(fp, p[0]) for fp, pads in layouts.items() for p in pads}), 1)}
        text.extend((f'(net {v} "P{v}")' for v in nets.values()))
        for index, (fp, pads) in enumerate(sorted(layouts.items()), 1):
            left = min(((a - w / 2) * scale for _, a, b, w, h, d in pads))
            right = max(((a + w / 2) * scale for _, a, b, w, h, d in pads))
            top = min(((-b - h / 2) * scale for _, a, b, w, h, d in pads))
            bottom = max(((-b + h / 2) * scale for _, a, b, w, h, d in pads))
            if x + right - left > 590:
                x, y, row_height = (5, y + row_height + 6, 0)
            text.append(f'(footprint "{fp}" (layer "F.Cu") (at {x - left:.6f} {y - top:.6f}) (property "Reference" "X{index}" (at 0 0) (layer "F.SilkS") (hide yes))')
            for n, a, b, w, h, d in pads:
                kind = 'thru_hole' if d else 'smd'
                layers = '"*.Cu" "*.Mask"' if d else '"F.Cu" "F.Mask" "F.Paste"'
                drill = f'(drill {d * scale:.6f})' if d else ''
                text.append(f'(pad "{n}" {kind} rect (at {a * scale:.6f} {-b * scale:.6f}) (size {w * scale:.6f} {h * scale:.6f}) {drill} (layers {layers}) (net {nets[fp, n]} "P{nets[fp, n]}"))')
            text.append(')')
            x += right - left + 6
            row_height = max(row_height, bottom - top)
        text.append(f'(gr_rect (start 0 0) (end 600 {y + row_height + 6:.4f}) (stroke (width 0.1) (type default)) (fill none) (layer "Edge.Cuts")))')
        board.write_text('\n'.join(text), encoding='utf8')
        import json
        result = subprocess.run([cli, 'pcb', 'drc', '--format', 'json', '--severity-error', '-o', str(report), str(board)], env=dict(os.environ, KICAD_CONFIG_HOME=tmp, KICAD_DOCUMENTS_HOME=tmp), capture_output=True)
        if result.returncode:
            raise RuntimeError(result.stdout + result.stderr)
        violations = json.loads(report.read_text(encoding='utf-8-sig'))['violations']
        print('Pad-only board DRC errors:', len(violations))
        assert not violations, violations[:2]
        bad = board.read_text(encoding='utf8').rstrip()[:-1]
        bad += '(footprint "CONTROL" (layer "F.Cu") (at 2 2) (pad "1" smd rect (at 0 0) (size 1 1) (layers "F.Cu") (net 1 "P1")) (pad "2" smd rect (at 0.1 0) (size 1 1) (layers "F.Cu") (net 2 "P2"))))'
        board.write_text(bad, encoding='utf8')
        report.unlink()
        subprocess.run(result.args, env=dict(os.environ, KICAD_CONFIG_HOME=tmp, KICAD_DOCUMENTS_HOME=tmp), check=True, capture_output=True)
        assert any((v['type'] in ('shorting_items', 'clearance') for v in json.loads(report.read_text(encoding='utf-8-sig'))['violations']))
        print('DRC control short detected')
if '--source-only' in sys.argv:
    sys.exit(0)
for edition in ('TechRobot', 'TechRobot-Essential'):
    f = Path('Project Outputs for ' + edition, edition + '.IntLib')
    p = openfile(str(f))
    l = child(p, 'PCBLib', True)
    x = io.BytesIO(zlib.decompress(read(p, 'LibCrossRef.Txt')[1:]))

    def u():
        return struct.unpack('<I', x.read(4))[0]

    def st():
        return x.read(u())[1:].decode('cp1252')
    ids = set()
    fps = {}
    symbols = {}
    sources = {Path(x).name: Path(x).resolve() for x in re.findall('^DocumentPath=(.*)$', Path(edition + '.LibPkg').read_text(encoding='cp1252').split('[OutputGroup1]')[0], re.M)}
    for j in range(u()):
        id = st()
        assert id not in ids
        ids.add(id)
        sch = st()
        assert u() == 1
        desc = st()
        path = st()
        symbols[sch.split('\\')[-1]] = sources[Path(path).name]
        n = u()
        assert n > 0, id
        for i in range(n):
            fp = st()
            typ = st()
            assert u() == 1
            item = st().split('\\')[-1]
            source_path = Path(st())
            path = (Path(catalog[id]['folder']) / catalog[id]['pcblib']).resolve()
            assert path.name.lower() == source_path.name.lower()
            assert fp == pinsets[id][0], id
            assert typ == 'PCBLIB'
            fps.setdefault((item, path), set()).add(fp)
    assert ids == {r['design_id'] for r in rows if '-' not in f.stem or r['edition'] == 'Essential'}
    print(f, len(ids), sum(map(len, fps.values())))
    folder = child(p, 'SchLib', True)
    for key, file in symbols.items():
        assert zlib.decompress(stream(folder, key, file.stat().st_size + 500000)[1:]) == file.read_bytes(), file
    call(folder, 2)
    for (item, path), group in fps.items():
        b = zlib.decompress(stream(l, item, path.stat().st_size + 500000)[1:])
        assert b == path.read_bytes(), path
        lib = openfile(str(path))
        q = child(lib, 'Library', True)
        m = child(q, 'Models', True)
        models = {re.search(b'\\bID=([^|]+)', v)[1]: i for i, (_, v) in enumerate(blocks(read(m, 'Data')))}
        for fp in group:
            obj = child(lib, fp[:31], True)
            data = read(obj, 'Data')
            call(obj, 2)
            match = re.findall(b'MODELID=([^|]+)', data)
            assert bool(match) == (fp not in holes), (path, fp)
            for key in match:
                a = zlib.decompress(stream(m, str(models[key]), 6000000))
                assert b'ISO-10303-21' in a
        for v in [m, q, lib]:
            call(v, 2)
    call(l, 2)
    call(p, 2)
print('PASS')
