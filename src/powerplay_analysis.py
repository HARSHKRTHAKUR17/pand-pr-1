def powerplay_runs(deliveries):

    powerplay = deliveries[
        deliveries["Phase"] == "Powerplay"
    ]

    return (
        powerplay
        .groupby("batting_team")
        ["total_runs"]
        .sum()
        .sort_values(
            ascending=False
        )
    )


def death_over_runs(deliveries):

    death = deliveries[
        deliveries["Phase"] == "Death"
    ]

    return (
        death
        .groupby("batting_team")
        ["total_runs"]
        .sum()
        .sort_values(
            ascending=False
        )
    )