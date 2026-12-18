# ----- ВАШ КОД -----
def ca_step(G, ug, ul, p, f):
    G = G.copy()
    burned = 0
    # 1) ріст: порожня клітина стає деревом, якщо ug < p
    G[(G == 0) & (ug < p)] = 1
    # 2) блискавка: дерево (зокрема щойно виросле) загоряється, якщо ul < f
    hit = (G == 1) & (ul < f)
    # 3) згоряє весь зв'язний гай (4 сусіди), у якому є хоч одне влучене дерево
    if hit.any():
        lab, _ = ndimage.label(G == 1, structure=VN)
        fire = np.isin(lab, np.unique(lab[hit]))
        burned = int(fire.sum())
        G[fire] = 0
    return G, burned
# ----- КІНЕЦЬ -----
