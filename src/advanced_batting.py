import pandas as pd
import numpy as np


def consistency_score(deliveries):

    player_match_runs = (

        deliveries

        .groupby(
            ["batter", "match_id"]
        )["batsman_runs"]

        .sum()

        .reset_index()

    )

    stats = (

        player_match_runs

        .groupby("batter")

        .agg({

            "batsman_runs": [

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


def season_orange_cap(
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
                "batter"
            ]
        )["batsman_runs"]

        .sum()

        .reset_index()

        .sort_values(
            [
                "season",
                "batsman_runs"
            ],
            ascending=False
        )

    )


def boundary_dependency(deliveries):

    boundary_runs = (

        deliveries[
            deliveries["batsman_runs"] >= 4
        ]

        .groupby("batter")
        ["batsman_runs"]

        .sum()

    )

    total_runs = (

        deliveries

        .groupby("batter")
        ["batsman_runs"]

        .sum()

    )

    stats = pd.DataFrame({

        "Boundary Runs":
        boundary_runs,

        "Total Runs":
        total_runs

    })

    stats = stats.fillna(0)

    stats["Dependency"] = (

        stats["Boundary Runs"]

        /

        stats["Total Runs"]

    ) * 100

    return stats.sort_values(
        by="Dependency",
        ascending=False
    )


def batting_average(deliveries):

    runs = (

        deliveries

        .groupby("batter")
        ["batsman_runs"]

        .sum()

    )

    dismissals = (

        deliveries

        .groupby("batter")
        ["is_wicket"]

        .sum()

    )

    stats = pd.DataFrame({

        "Runs": runs,

        "Dismissals": dismissals

    })

    stats = stats[
        stats["Dismissals"] > 0
    ]

    stats["Average"] = (

        stats["Runs"]

        /

        stats["Dismissals"]

    )

    return (

        stats

        .sort_values(
            by="Average",
            ascending=False
        )

    )