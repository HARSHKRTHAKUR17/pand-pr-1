def team_runs(deliveries):

    return (
        deliveries
        .groupby("batting_team")["total_runs"]
        .sum()
        .sort_values(ascending=False)
    )


def matches_won(matches):

    return (
        matches["winner"]
        .value_counts()
    )


def toss_impact(matches):

    toss_wins = (
        matches["toss_winner"]
        ==
        matches["winner"]
    ).sum()

    return round(
        toss_wins /
        len(matches) * 100,
        2
    )