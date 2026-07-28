"""Module reserve_calc (revision 20) for dev-sandbox."""


def min_reserve_xlm(subentries: int, base_reserve: float = 0.5) -> float:
    if subentries < 0: raise ValueError('negative subentries')
    return round((2 + subentries) * base_reserve, 7)
