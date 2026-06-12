import pandas as pd


def top_wicket_takers(deliveries):

    return (
        deliveries
        .groupby("bowler")["is_wicket"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )


def economy_rate(deliveries):

    runs_given = (
        deliveries
        .groupby("bowler")["total_runs"]
        .sum()
    )

    balls = (
        deliveries
        .groupby("bowler")
        .size()
    )

    stats = pd.DataFrame({
        "Runs Given": runs_given,
        "Balls": balls
    })

    stats["Overs"] = (
        stats["Balls"] / 6
    )

    stats["Economy"] = (
        stats["Runs Given"]
        /
        stats["Overs"]
    )

    return (
        stats
        .sort_values(
            by="Economy"
        )
        .head(10)
    )


def season_purple_cap(
        matches,
        deliveries
):

    merged = pd.merge(

        deliveries,

        matches[
            [
                "id",
                "season"
            ]
        ],

        left_on="match_id",
        right_on="id"

    )

    return (

        merged

        .groupby(
            [
                "season",
                "bowler"
            ]
        )["is_wicket"]

        .sum()

        .reset_index()

        .sort_values(
            [
                "season",
                "is_wicket"
            ],
            ascending=False
        )

    )