"""Kiểm tra dữ liệu bảng (đơn vị–năm). Chỉ đọc, không sửa dữ liệu gốc.

Ví dụ:
    python kiem_tra_du_lieu_bang.py du_lieu.dta --id id --year year \
        --vars lnexp_i lnimp_i lnei ens aginf \
        --identity "lnei=lnexp_i-lnimp_i" \
        --unit-range ens aginf --common op tpu --out kiem_tra

Đầu ra: in báo cáo ra màn hình; ghi mo_ta.csv, thieu_theo_don_vi.csv và
sai_lech_<ten>.csv (nếu có đẳng thức bị vi phạm) vào thư mục --out.
Đọc được .dta, .csv, .xlsx. Cần pandas (và openpyxl cho .xlsx).
"""
import argparse
import re
from pathlib import Path

import pandas as pd


def read_any(path: Path) -> pd.DataFrame:
    suf = path.suffix.lower()
    if suf == '.dta':
        return pd.read_stata(path, convert_categoricals=False)
    if suf == '.csv':
        return pd.read_csv(path)
    if suf in ('.xlsx', '.xls'):
        return pd.read_excel(path)
    raise ValueError('Định dạng chưa hỗ trợ: ' + suf)


def parse_identity(expr: str):
    """'lnei=lnexp_i-lnimp_i' -> ('lnei', [('+','lnexp_i'), ('-','lnimp_i')])"""
    lhs, rhs = [s.strip() for s in expr.split('=')]
    terms = re.findall(r'([+-]?)\s*([A-Za-z_]\w*)', rhs)
    return lhs, [(s or '+', v) for s, v in terms]


def audit(a):
    df = read_any(a.input)
    out = a.out
    out.mkdir(parents=True, exist_ok=True)
    idv, yr = a.id, a.year
    need = {idv, yr, *a.vars, *a.unit_range, *a.common}
    for e in a.identity:
        lhs, terms = parse_identity(e)
        need |= {lhs, *[v for _, v in terms]}
    missing_cols = sorted(need.difference(df.columns))
    if missing_cols:
        raise SystemExit('Thiếu biến trong file: ' + ', '.join(missing_cols))

    print('== Cấu trúc ==')
    print('Kích thước:', df.shape)
    print('Số đơn vị:', df[idv].nunique(), '| Năm:', int(df[yr].min()), '-', int(df[yr].max()))
    dup = int(df.duplicated([idv, yr]).sum())
    print('Trùng đơn vị-năm:', dup)
    per = df.groupby(idv)[yr].agg(['min', 'max', 'nunique', 'size'])
    nyears = int(df[yr].max() - df[yr].min() + 1)
    balanced = bool(((per['nunique'] == nyears) & (per['size'] == nyears)).all())
    print('Bảng cân bằng (mọi đơn vị đủ %d năm, không trùng):' % nyears, balanced)
    if not balanced:
        print(per[(per['nunique'] != nyears) | (per['size'] != nyears)].to_string())
    print('Thiếu mã đơn vị hoặc năm:', int(df[[idv, yr]].isna().any(axis=1).sum()))

    print('\n== Giá trị thiếu ==')
    cols = list(dict.fromkeys([*a.vars, *a.unit_range, *a.common]))
    if cols:
        miss = df[cols].isna().sum()
        print(miss[miss > 0].to_string() if (miss > 0).any() else 'Không có')
        by_unit = df.groupby(idv)[cols].apply(lambda g: g.isna().sum())
        by_unit = by_unit.loc[by_unit.sum(axis=1) > 0]
        by_unit.to_csv(out / 'thieu_theo_don_vi.csv')
        desc = df[cols].describe().T[['count', 'mean', 'std', 'min', 'max']]
        desc.to_csv(out / 'mo_ta.csv', float_format='%.8f')
        print('\n== Thống kê mô tả ==')
        print(desc.to_string(float_format=lambda v: f'{v:.4f}'))

    if a.common:
        print('\n== Biến chung mọi đơn vị (phải có 1 giá trị mỗi năm) ==')
        for v in a.common:
            k = int(df.groupby(yr)[v].nunique().max())
            print(f'{v}: số giá trị khác nhau lớn nhất trong một năm = {k}', '(đạt)' if k <= 1 else '(KHÔNG ĐẠT)')

    for e in a.identity:
        lhs, terms = parse_identity(e)
        rhs = sum((df[v] if s == '+' else -df[v]) for s, v in terms)
        diff = (df[lhs] - rhs)
        bad = diff.abs() > a.tol
        name = re.sub(r'\W+', '_', lhs)
        print(f'\n== Đẳng thức {e} (sai số cho phép {a.tol}) ==')
        print('Số dòng vi phạm:', int(bad.sum()), '| Không tính được (thiếu):', int(diff.isna().sum()))
        if bad.any():
            print('Sai lệch tuyệt đối: trung bình %.6f, lớn nhất %.6f' % (diff[bad].abs().mean(), diff[bad].abs().max()))
            keep = [c for c in ('country', idv, yr) if c in df.columns] + [lhs] + [v for _, v in terms]
            rep = df.loc[bad, keep].copy()
            rep['sai_lech'] = diff[bad]
            rep.to_csv(out / f'sai_lech_{name}.csv', index=False)
            print(rep.head(10).to_string(index=False))

    for v in a.unit_range:
        n = int(((df[v] < 0) | (df[v] > 1)).sum())
        print(f'\n{v}: số quan sát ngoài [0;1] = {n}')

    print('\nĐã ghi kết quả vào', out.resolve())


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('input', type=Path)
    p.add_argument('--id', default='id')
    p.add_argument('--year', default='year')
    p.add_argument('--vars', nargs='*', default=[])
    p.add_argument('--identity', action='append', default=[], help='Ví dụ "lnei=lnexp_i-lnimp_i"; dùng nhiều lần được')
    p.add_argument('--unit-range', nargs='*', default=[], help='Biến phải nằm trong [0;1]')
    p.add_argument('--common', nargs='*', default=[], help='Biến chung mọi đơn vị (giá dầu, TPU)')
    p.add_argument('--tol', type=float, default=1e-5)
    p.add_argument('--out', type=Path, default=Path('kiem_tra'))
    audit(p.parse_args())
