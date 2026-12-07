"""FIDE K-factor rules and the Elo rating change formula (standard time control)."""
import argparse


def k_factor(rating, games_played, age=None, reached_2400=False):
    """Return the FIDE development coefficient K.

    K = 40 for a player with fewer than 30 rated games, and for a player
        under 18 whose rating is still below 2300
    K = 10 once a published rating has ever reached 2400 (it stays 10)
    K = 20 otherwise
    """
    if rating < 0 or games_played < 0:
        raise ValueError("rating and games_played must be non-negative")
    if reached_2400 or rating >= 2400:
        return 10
    if games_played < 30:
        return 40
    if age is not None and age < 18 and rating < 2300:
        return 40
    return 20


def expected_score(rating, opponent, cap=True):
    """Expected score E = 1 / (1 + 10 ** ((Rb - Ra) / 400)).

    With cap=True the FIDE rule applies: a rating difference larger than
    400 points is treated as exactly 400.
    """
    diff = opponent - rating
    if cap:
        diff = max(-400, min(400, diff))
    return 1.0 / (1.0 + 10 ** (diff / 400.0))


def rating_change(rating, opponent, score, k):
    """Rating points gained (positive) or lost for one game. score is 1, 0.5 or 0."""
    if score not in (0, 0.5, 1):
        raise ValueError("score must be 0, 0.5 or 1")
    return k * (score - expected_score(rating, opponent))


def main(argv=None):
    p = argparse.ArgumentParser(prog="fide-k-factor", description="FIDE K-factor and rating change for one game")
    p.add_argument("rating", type=int)
    p.add_argument("opponent", type=int)
    p.add_argument("score", type=float, choices=[0, 0.5, 1])
    p.add_argument("--games", type=int, default=30, help="rated games played so far (default 30)")
    p.add_argument("--age", type=int, help="player age, if under 18 matters")
    p.add_argument("--reached-2400", action="store_true", help="a published rating has ever reached 2400")
    a = p.parse_args(argv)
    k = k_factor(a.rating, a.games, a.age, a.reached_2400)
    e = expected_score(a.rating, a.opponent)
    d = rating_change(a.rating, a.opponent, a.score, k)
    print(f"K = {k}")
    print(f"expected score = {e:.3f}")
    print(f"rating change = {d:+.1f}")
    print(f"new rating = {a.rating + d:.1f}")
    return 0
