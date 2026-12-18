"""Tiny reader for the Census cartographic boundary shapefile (polygons only, no libraries needed).
Download: https://www2.census.gov/geo/tiger/GENZ2020/shp/cb_2020_us_state_500k.zip  (U.S. Census Bureau, public domain)
read_states(path_without_extension) -> {state or territory name: [ring, ring, ...]}, each ring a list of (lon, lat)
"""
import struct

def read_states(base):
    dbf = open(base + '.dbf', 'rb').read()
    n, hlen, rlen = struct.unpack('<IHH', dbf[4:12])
    fields = []; off = 32
    while dbf[off] != 0x0D:
        fields.append((dbf[off:off + 11].split(b'\0')[0].decode(), dbf[off + 16])); off += 32
    names = []
    for i in range(n):
        rec = dbf[hlen + i * rlen: hlen + (i + 1) * rlen]; p = 1; row = {}
        for fname, flen in fields:
            row[fname] = rec[p:p + flen].decode('utf-8', 'replace').strip(); p += flen
        names.append(row['NAME'])
    shp = open(base + '.shp', 'rb').read()
    pos = 100; out = {}; i = 0
    while pos < len(shp):
        _, words = struct.unpack('>ii', shp[pos:pos + 8]); body = shp[pos + 8: pos + 8 + words * 2]; pos += 8 + words * 2
        st = struct.unpack('<i', body[:4])[0]
        if st == 5:
            nparts, npts = struct.unpack('<ii', body[36:44])
            parts = list(struct.unpack('<%di' % nparts, body[44:44 + 4 * nparts])) + [npts]
            ptoff = 44 + 4 * nparts
            pts = struct.unpack('<%dd' % (2 * npts), body[ptoff:ptoff + 16 * npts])
            rings = []
            for a, b in zip(parts, parts[1:]):
                rings.append([(pts[2 * k], pts[2 * k + 1]) for k in range(a, b)])
            out.setdefault(names[i], []).extend(rings)
        i += 1
    return out
