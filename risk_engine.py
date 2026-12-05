"""Illustrative risk scoring; not a regulatory classification."""

def tier(score):
    if not 0 <= score <= 100:
        raise ValueError('Score must be between 0 and 100')
    return 'Critical' if score > 75 else 'High' if score > 50 else 'Medium' if score > 25 else 'Low'

def inherent(ratings, weights):
    if len(ratings) != len(weights) or sum(weights) != 100 or any(w < 0 for w in weights) or any(not 0 <= r <= 5 for r in ratings):
        raise ValueError('Use ratings 0–5 and nonnegative weights totaling 100')
    return round(sum(r*w/5 for r,w in zip(ratings,weights)),2)
