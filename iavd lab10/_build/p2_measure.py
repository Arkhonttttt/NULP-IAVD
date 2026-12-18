# ----- ВАШ КОД -----
def make_my_measure(city, places_xy, radius, start, dur):
    dx = city.bx[city.day_b]; dy = city.by[city.day_b]          # координати місця дня кожного агента
    near = np.zeros(city.N, bool)
    for _, px, py in places_xy:
        near |= np.hypot(dx - px, dy - py) <= radius
    mask = near & (city.role != 3)                              # роль «вдома» місця дня не має
    def custom(day):
        if start <= day < start + dur:
            return mask
        return None
    return custom
# ----- КІНЕЦЬ -----
