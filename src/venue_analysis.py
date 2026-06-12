import pandas as pd


def merge_match_data(
        matches,
        deliveries
):

    return pd.merge(

        deliveries,

        matches[
            [
                "id",
                "venue",
                "season"
            ]
        ],

        left_on="match_id",
        right_on="id",

        how="left"

    )


def highest_scoring_venues(merged):

    return (
        merged
        .groupby("venue")
        ["total_runs"]
        .mean()
        .sort_values(
            ascending=False
        )
    )


def venues_with_most_sixes(merged):

    return (
        merged[
            merged["batsman_runs"] == 6
        ]
        .groupby("venue")
        .size()
        .sort_values(
            ascending=False
        )
    )