def detect_verbosity_bias(pairs: list[tuple[int, int, str]]) -> dict:
    """pairs: (len_a, len_b, winner 'A'|'B')"""
    longer_wins = sum(1 for la, lb, w in pairs if (w == 'A' and la > lb) or (w == 'B' and lb > la))
    rate = round(longer_wins / max(1, len(pairs)), 4)
    return {'longer_win_rate': rate, 'biased': rate > 0.75}
