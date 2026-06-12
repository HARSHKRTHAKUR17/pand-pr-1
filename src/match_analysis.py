def highest_team_scores(deliveries):

    scores = (

        deliveries

        .groupby(
            [
                "match_id",
                "inning",
                "batting_team"
            ]
        )

        ["total_runs"]

        .sum()

        .reset_index()

    )

    return (

        scores

        .sort_values(
            by="total_runs",
            ascending=False
        )

    )