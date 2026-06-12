import pandas as pd
import numpy as np


def bowling_strike_rate(deliveries):

    wickets = (
        deliveries
        .groupby("bowler")["is_wicket"]
        .sum()
    )

    balls = (
        deliveries
        .groupby("bowler")
        .size()
    )

    stats = pd.DataFrame({
        "Balls": balls,
        "Wickets": wickets
    })

    stats = stats[
        stats["Wickets"] > 0
    ]

    stats["Strike Rate"] = (
        stats["Balls"]
        /
        stats["Wickets"]
    )

    return stats.sort_values(
        by="Strike Rate"
    )


def dot_ball_percentage(deliveries):

    dots = (
        deliveries
        .groupby("bowler")["is_dot_ball"]
        .sum()
    )

    balls = (
        deliveries
        .groupby("bowler")
        .size()
    )

    stats = pd.DataFrame({
        "Dots": dots,
        "Balls": balls
    })

    stats["Dot %"] = (
        stats["Dots"]
        /
        stats["Balls"]
    ) * 100

    return stats.sort_values(
        by="Dot %",
        ascending=False
    )


def death_over_economy(deliveries):

    death = deliveries[
        deliveries["Phase"] == "Death"
    ]

    runs = (
        death
        .groupby("bowler")
        ["total_runs"]
        .sum()
    )

    balls = (
        death
        .groupby("bowler")
        .size()
    )

    stats = pd.DataFrame({
        "Runs": runs,
        "Balls": balls
    })

    stats["Overs"] = (
        stats["Balls"] / 6
    )

    stats["Economy"] = (
        stats["Runs"]
        /
        stats["Overs"]
    )

    return stats.sort_values(
        by="Economy"
    )


def wickets_per_match(deliveries):

    player_match = (

        deliveries

        .groupby(
            [
                "bowler",
                "match_id"
            ]
        )["is_wicket"]

        .sum()

        .reset_index()

    )

    stats = (

        player_match

        .groupby("bowler")

        .agg({

            "is_wicket": "mean"

        })

    )

    stats.columns = [
        "Avg Wickets"
    ]

    return stats.sort_values(
        by="Avg Wickets",
        ascending=False
    )


def bowling_consistency(deliveries):

    player_match = (

        deliveries

        .groupby(
            [
                "bowler",
                "match_id"
            ]
        )["is_wicket"]

        .sum()

        .reset_index()

    )

    stats = (

        player_match

        .groupby("bowler")

        .agg({

            "is_wicket": [
                "mean",
                "std"
            ]

        })

    )

    stats.columns = [
        "Average",
        "Std"
    ]

    stats = stats.fillna(0)

    stats["Consistency"] = np.where(

        stats["Std"] == 0,

        stats["Average"],

        stats["Average"]
        /
        stats["Std"]

    )

    return stats.sort_values(
        by="Consistency",
        ascending=False
    )