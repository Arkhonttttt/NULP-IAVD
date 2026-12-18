# ----- ВАШ КОД -----
def rs_hurst(x, ns=NS):
    x = np.asarray(x, float); vals = np.zeros(len(ns))
    for i, n in enumerate(ns):
        w = x[:len(x) // n * n].reshape(-1, n)          # неперекривні вікна, хвіст відкинуто
        y = np.cumsum(w - w.mean(1, keepdims=True), 1)   # накопичене відхилення у вікні
        R = y.max(1) - y.min(1); S = w.std(1)            # ddof = 0
        ok = S > 0
        vals[i] = np.mean(R[ok] / S[ok])
    H = np.polyfit(np.log(ns), np.log(vals), 1)[0]
    return float(H), vals

def dfa_alpha(x, ns=NS):
    x = np.asarray(x, float); y = np.cumsum(x - x.mean())   # профіль усього ряду
    vals = np.zeros(len(ns))
    for i, n in enumerate(ns):
        w = y[:len(y) // n * n].reshape(-1, n); t = np.arange(n)
        c = np.polyfit(t, w.T, 1)                       # лінійний тренд у кожному вікні
        trend = np.outer(c[0], t) + c[1][:, None]
        vals[i] = np.sqrt(np.mean((w - trend) ** 2))   # F(n) = sqrt(F²(n))
    a = np.polyfit(np.log(ns), np.log(vals), 1)[0]
    return float(a), vals
# ----- КІНЕЦЬ -----
