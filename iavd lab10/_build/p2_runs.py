# ----- ВАШ КОД -----
def runs_needed(peaks, rel=0.05):
    peaks = np.asarray(peaks, float); L = len(peaks)
    ok = [1.96 * peaks[:m].std(ddof=1) / np.sqrt(m) <= rel * peaks[:m].mean() for m in range(2, L + 1)]
    n = L + 1                                   # якщо умова не виконується навіть на всіх
    for m in range(L, 1, -1):                   # ідемо від кінця: найменше n, з якого умова тримається до L
        if ok[m - 2]: n = m
        else: break
    return n
BAND_NARROWS = 'ні'
# ----- КІНЕЦЬ -----
