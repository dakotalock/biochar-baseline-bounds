"""Destructive-cohort dry mass check on the openly archived Brunei experiment."""
import csv
import hashlib
import io
import statistics
import sys
import urllib.request
from collections import defaultdict
from openpyxl import load_workbook

URL = ('https://zenodo.org/records/14805773/files/'
       'Wood_Decomposition_Experiment_Data.xlsx?download=1')
MD5 = 'f15572b7d82506df4ad395ce346f354f'
YEARS = (2, 6, 8)
DAYS = (731, 2192, 2895)


def envelope(m, n, p, k):
    """Sharp range for E[X**k] given E[X], E[X**p] and 0 <= X <= 1."""
    if not 1 < p < k:
        raise ValueError('require 1 < p < k')
    if not 0 <= m <= 1 or not m**p <= n <= m:
        return None
    if m in (0, 1):
        return m, m
    low = m * (n / m)**((k - 1) / (p - 1))
    left, right = 0., m
    for _ in range(65):
        a = (left + right) / 2
        w = (m - a) / (1 - a)
        if w + (1 - w) * a**p > n:
            left = a
        else:
            right = a
    a = (left + right) / 2
    w = (m - a) / (1 - a)
    return low, w + (1 - w) * a**k


def read_cells(path=None):
    if path:
        with open(path, 'rb') as fp:
            payload = fp.read()
    else:
        with urllib.request.urlopen(URL, timeout=40) as fp:
            payload = fp.read()
    if hashlib.md5(payload).hexdigest() != MD5:
        raise ValueError('Zenodo file differs from the archived checksum')
    table = load_workbook(io.BytesIO(payload), read_only=True, data_only=True)['DATA']
    rows = iter(table.values)
    header = next(rows)
    cells = defaultdict(list)
    seen = {}
    for items in rows:
        r = dict(zip(header, items))
        y, g, pos = r['Years'], r['Type'], r['Position']
        if y not in YEARS or g not in ('Plain', 'Wrapped') or pos not in range(1, 8):
            continue
        i, f = r['Original_g'], r['Mass_g']
        if not isinstance(i, (float, int)) or not isinstance(f, (float, int)):
            continue
        if not (i > 0 and f >= 0):
            raise ValueError('invalid mass')
        block = (g, y, r['Stick'], r['Block_ID'])
        data = (pos, i, f)
        if block in seen:
            if seen[block] != data:
                raise ValueError('conflicting repeats')
            continue
        seen[block] = data
        cells[g, pos, y].append((r['Stick'], i, f))
    return cells


def main(path=None):
    cells = read_cells(path)
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(['mesh_treatment','position_strata','basis','n2','n6','n8',
                  'sticks2','sticks6','sticks8','mass2','mass6','mass8',
                  'bound8_low','bound8_high','verdict','distance_outside'])
    for g in ('Plain', 'Wrapped'):
        common = [pos for pos in range(1, 8)
                  if all(cells[g, pos, y] for y in YEARS)]
        for poses in [(pos,) for pos in common] + [tuple(common)]:
            subgroups = [[cells[g, pos, y] for pos in poses] for y in YEARS]
            stocks = [statistics.mean(sum(f for _, i, f in sub)/sum(i for _, i, f in sub)
                                      for sub in groups) for groups in subgroups]
            block_n = [sum(len(sub) for sub in groups) for groups in subgroups]
            stick_n = [len(set(s for sub in groups for s, _, _ in sub))
                       for groups in subgroups]
            m, n, h = stocks
            for basis, ages in (('elapsed_days', DAYS), ('nominal_years', YEARS)):
                br = envelope(m, n, ages[1]/ages[0], ages[2]/ages[0])
                vals = ('', '', 'calibration_infeasible', '')
                if br:
                    lo, hi = br
                    gap, verdict = ((lo-h, 'below') if h < lo else
                                    (h-hi, 'above') if h > hi else (0., 'inside'))
                    vals = (f'{lo:.7f}', f'{hi:.7f}', verdict, f'{gap:.7f}')
                out.writerow([g, '-'.join(map(str,poses)), basis, *block_n, *stick_n,
                              *(f'{x:.7f}' for x in stocks), *vals])


if __name__ == '__main__':
    if len(sys.argv) > 2:
        raise SystemExit('Usage: python3 validation/brunei_hindcast.py [archived.xlsx]')
    main(sys.argv[1] if len(sys.argv) == 2 else None)
