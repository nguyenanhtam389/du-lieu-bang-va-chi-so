"""Hàm xây chỉ số tổng hợp: min-max, trọng số CV, Sarma (2012), PCA lấy PC1 có xử lý thiếu.

Dùng như thư viện:
    from chi_so_tong_hop import minmax, cv_weights, sarma, pca_pc1_index
    z = minmax(df[['ENS1','ENS2','ENS3','ENS4','ENS5']], reverse=['ENS1','ENS2','ENS3'])
    w = cv_weights(df[['ENS1','ENS2','ENS3','ENS4','ENS5']])
    df['ens'] = sarma(z, w)
    df['tinf'], info = pca_pc1_index(df[['lnT1','lnT2','lnT3']])

Hoặc chạy thử: python chi_so_tong_hop.py --demo
Cần numpy và pandas.
"""
import numpy as np
import pandas as pd


def minmax(X: pd.DataFrame, reverse=()) -> pd.DataFrame:
    """Chuẩn hóa về [0;1] trên toàn mẫu; cột trong `reverse` được đảo chiều (1 - x)."""
    lo, hi = X.min(), X.max()
    Z = (X - lo) / (hi - lo)
    for c in reverse:
        Z[c] = 1 - Z[c]
    return Z


def zscore(X: pd.DataFrame) -> pd.DataFrame:
    return (X - X.mean()) / X.std(ddof=1)


def cv_weights(X: pd.DataFrame, warn_mean=0.05) -> pd.Series:
    """Trọng số theo hệ số biến thiên, tính trên giá trị gốc (chỉ báo dương, thang tỷ lệ).
    Cảnh báo khi |trung bình| nhỏ so với độ lệch chuẩn, vì CV khi đó vô nghĩa."""
    mu, sd = X.mean(), X.std(ddof=1)
    risky = mu.abs() < warn_mean * sd
    if risky.any():
        print('CẢNH BÁO: trung bình gần 0, CV không dùng được cho:', list(mu[risky].index))
    if (X.min() < 0).any():
        print('CẢNH BÁO: có giá trị âm; CV chỉ có nghĩa với biến dương:', list(X.columns[X.min() < 0]))
    cv = sd / mu
    return cv / cv.sum()


def sarma(Z: pd.DataFrame, w) -> pd.Series:
    """Chỉ số khoảng cách Sarma (2012). Z phải đã chuẩn hóa về [0;1]; w là trọng số (Series hoặc list)."""
    w = pd.Series(w, index=Z.columns, dtype=float)
    if ((Z < -1e-12) | (Z > 1 + 1e-12)).any().any():
        raise ValueError('Z phải nằm trong [0;1]: chuẩn hóa trước khi gộp')
    d = Z * w
    W = np.sqrt((w ** 2).sum())
    x1 = np.sqrt((d ** 2).sum(axis=1, min_count=len(w))) / W
    x2 = 1 - np.sqrt(((w - d) ** 2).sum(axis=1, min_count=len(w))) / W
    return 0.5 * (x1 + x2)


def pca_pc1_index(X: pd.DataFrame, anchor=None, standardize=True):
    """PCA trên ma trận tương quan của các quan sát đủ chỉ báo, lấy hệ số tải PC1 làm trọng số,
    rồi tính trung bình có trọng số trên các chỉ báo có dữ liệu với mẫu số là tổng |trọng số|.
    Dấu: neo theo cột `anchor` (hệ số tải của cột này dương) hoặc theo tổng hệ số tải dương.
    Trả về (chỉ số, thông tin)."""
    Z = zscore(X) if standardize else X.copy()
    full = Z.dropna()
    C = np.corrcoef(full.values, rowvar=False)
    vals, vecs = np.linalg.eigh(C)
    order = np.argsort(vals)[::-1]
    vals, vecs = vals[order], vecs[:, order]
    load = vecs[:, 0]   # vector riêng độ dài 1, giống e(L) của lệnh pca trong Stata.
    # Nhân với sqrt(giá trị riêng) ra hệ số tải theo nghĩa hẹp; chỉ số không đổi vì tử và mẫu cùng tỷ lệ.
    load = pd.Series(load, index=X.columns)
    sign = 1.0
    if anchor is not None:
        sign = 1.0 if load[anchor] > 0 else -1.0
    elif load.sum() < 0:
        sign = -1.0
    load = sign * load
    avail = Z.notna()
    num = (Z.fillna(0) * load).sum(axis=1)
    den = (avail * load.abs()).sum(axis=1)
    idx = num / den.replace(0, np.nan)
    info = {
        'he_so_tai': load,
        'phuong_sai_giai_thich': vals[0] / vals.sum(),
        'gia_tri_rieng': vals,
        'so_quan_sat_pca': len(full),
        'dong_gop_%': 100 * load.abs() / load.abs().sum(),
    }
    return idx, info


def report(name, s: pd.Series, w=None):
    print(f'\n[{name}] N={s.notna().sum()} mean={s.mean():.4f} sd={s.std():.4f} min={s.min():.4f} max={s.max():.4f}')
    if w is not None:
        print('  trọng số:', ', '.join(f'{k}={v:.3f}' for k, v in pd.Series(w).items()))


if __name__ == '__main__':
    import sys
    if '--demo' not in sys.argv:
        print(__doc__)
        sys.exit(0)
    rng = np.random.default_rng(1)
    n = 500
    base = rng.normal(size=n)
    df = pd.DataFrame({
        'T1': base + rng.normal(scale=.5, size=n),
        'T2': base + rng.normal(scale=.6, size=n),
        'T3': base + rng.normal(scale=.9, size=n),
        'E_good': rng.gamma(2, 2, size=n),
        'E_bad': rng.gamma(3, 1, size=n),
    })
    df.loc[rng.choice(n, 40, replace=False), 'T3'] = np.nan   # thiếu một chỉ báo
    idx, info = pca_pc1_index(df[['T1', 'T2', 'T3']])
    report('PCA', idx, info['he_so_tai'])
    print('  phương sai PC1: %.1f%%, N dùng cho PCA: %d' % (100 * info['phuong_sai_giai_thich'], info['so_quan_sat_pca']))
    Z = minmax(df[['E_good', 'E_bad']], reverse=['E_bad'])
    w = cv_weights(df[['E_good', 'E_bad']])
    s = sarma(Z, w)
    report('Sarma (CV)', s, w)
    assert s.between(0, 1).all()
    # CV trên điểm PCA (trung bình gần 0) phải bị cảnh báo
    cv_weights(pd.DataFrame({'pca': idx.dropna(), 'x': df['E_good']}).dropna())
    print('\nDemo chạy xong.')
