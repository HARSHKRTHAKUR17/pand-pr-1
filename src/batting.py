import pandas as pd


def top_run_scorers(deliveries):

    return (
        deliveries
        .groupby("batter")["batsman_runs"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )


def most_fours(deliveries):

    return (
        deliveries[
            deliveries["batsman_runs"] == 4
        ]
        .groupby("batter")
        .size()
        .sort_values(ascending=False)
        .head(10)
    )


def most_sixes(deliveries):

    return (
        deliveries[
            deliveries["batsman_runs"] == 6
        ]
        .groupby("batter")
        .size()
        .sort_values(ascending=False)
        .head(10)
    )


def strike_rate(deliveries):

    runs = (
        deliveries
        .groupby("batter")["batsman_runs"]
        .sum()
    )

    balls = (
        deliveries
        .groupby("batter")
        .size()
    )

    stats = pd.DataFrame({
        "Runs": runs,
        "Balls": balls
    })

    stats = stats[
        stats["Balls"] >= 100
    ]

    stats["Strike Rate"] = (
        stats["Runs"]
        /
        stats["Balls"]
    ) * 100

    return (
        stats
        .sort_values(
            by="Strike Rate",
            ascending=False
        )
        .head(10)
    )


def boundary_percentage(deliveries):

    boundaries = (
        deliveries
        .groupby("batter")["is_boundary"]
        .sum()
    )

    balls = (
        deliveries
        .groupby("batter")
        .size()
    )

    stats = pd.DataFrame({
        "Boundaries": boundaries,
        "Balls": balls
    })

    stats = stats[
        stats["Balls"] >= 100
    ]

    stats["Boundary %"] = (
        stats["Boundaries"]
        /
        stats["Balls"]
    ) * 100

    return (
        stats
        .sort_values(
            by="Boundary %",
            ascending=False
        )
        .head(10)
    )


def player_feature_table(deliveries):

    runs = (
        deliveries
        .groupby("batter")
        ["batsman_runs"]
        .sum()
    )

    balls = (
        deliveries
        .groupby("batter")
        .size()
    )

    boundaries = (
        deliveries
        .groupby("batter")
        ["is_boundary"]
        .sum()
    )

    sixes = (
        deliveries
        .groupby("batter")
        ["is_six"]
        .sum()
    )

    features = pd.DataFrame({

        "Runs": runs,
        "Balls": balls,
        "Boundaries": boundaries,
        "Sixes": sixes

    })

    features["Strike Rate"] = (

        features["Runs"]

        /

        features["Balls"]

    ) * 100

    features["Boundary %"] = (

        features["Boundaries"]

        /

        features["Balls"]

    ) * 100

    features["Six %"] = (

        features["Sixes"]

        /

        features["Balls"]

    ) * 100

    return (

        features

        .sort_values(
            by="Runs",
            ascending=False
        )

    )