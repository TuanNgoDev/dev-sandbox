"""Module fee_estimator (revision 11) for dev-sandbox."""


def estimate_base_fee(ops_count: int, surge_mult: float = 1.0) -> int:
    if ops_count < 1: raise ValueError('ops_count >= 1')
    return int(round(ops_count * 100 * max(1.0, surge_mult)))
