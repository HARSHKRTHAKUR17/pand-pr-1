from src.load_data import load_data
from src.cleaning import clean_data
from src.feature_engineering import create_features

from src.batting import (
    top_run_scorers,
    most_fours,
    most_sixes,
    strike_rate,
    boundary_percentage,
    player_feature_table
)

from src.advanced_batting import (
    consistency_score,
    season_orange_cap,
    boundary_dependency,
    batting_average
)

from src.bowling import (
    top_wicket_takers,
    economy_rate,
    season_purple_cap
)

from src.advanced_bowling import (
    bowling_strike_rate,
    dot_ball_percentage,
    death_over_economy,
    wickets_per_match,
    bowling_consistency
)

from src.team_analysis import (
    team_runs,
    matches_won,
    toss_impact
)

from src.advanced_team import (
    phase_analysis,
    death_over_specialists,
    team_strength_index
)

from src.venue_analysis import (
    merge_match_data,
    highest_scoring_venues,
    venues_with_most_sixes
)

from src.powerplay_analysis import (
    powerplay_runs,
    death_over_runs
)

from src.match_analysis import (
    highest_team_scores
)

from src.pivot_analysis import (
    batter_vs_team,
    bowler_vs_team
)


# ===================================
# LOAD DATA
# ===================================

matches, deliveries = load_data()

# ===================================
# CLEAN DATA
# ===================================

matches, deliveries = clean_data(
    matches,
    deliveries
)

# ===================================
# FEATURE ENGINEERING
# ===================================

deliveries = create_features(
    deliveries
)

# ===================================
# BATTING ANALYTICS
# ===================================

print("\nTOP RUN SCORERS")
print(top_run_scorers(deliveries))

print("\nMOST FOURS")
print(most_fours(deliveries))

print("\nMOST SIXES")
print(most_sixes(deliveries))

print("\nSTRIKE RATE")
print(strike_rate(deliveries))

print("\nBOUNDARY PERCENTAGE")
print(boundary_percentage(deliveries))

print("\nPLAYER FEATURE TABLE")
print(player_feature_table(deliveries).head(20))

# ===================================
# ADVANCED BATTING
# ===================================

print("\nCONSISTENCY SCORE")
print(consistency_score(deliveries).head(10))

print("\nBATTING AVERAGE")
print(batting_average(deliveries).head(10))

print("\nBOUNDARY DEPENDENCY")
print(boundary_dependency(deliveries).head(10))

print("\nSEASON ORANGE CAP")
print(
    season_orange_cap(
        matches,
        deliveries
    ).head(20)
)

# ===================================
# BOWLING ANALYTICS
# ===================================

print("\nTOP WICKETS")
print(top_wicket_takers(deliveries))

print("\nECONOMY RATE")
print(economy_rate(deliveries))

print("\nSEASON PURPLE CAP")
print(
    season_purple_cap(
        matches,
        deliveries
    ).head(20)
)

# ===================================
# ADVANCED BOWLING
# ===================================

print("\nBOWLING STRIKE RATE")
print(
    bowling_strike_rate(
        deliveries
    ).head(10)
)

print("\nDOT BALL %")
print(
    dot_ball_percentage(
        deliveries
    ).head(10)
)

print("\nDEATH OVER ECONOMY")
print(
    death_over_economy(
        deliveries
    ).head(10)
)

print("\nWICKETS PER MATCH")
print(
    wickets_per_match(
        deliveries
    ).head(10)
)

print("\nBOWLING CONSISTENCY")
print(
    bowling_consistency(
        deliveries
    ).head(10)
)

# ===================================
# TEAM ANALYTICS
# ===================================

print("\nTEAM RUNS")
print(team_runs(deliveries))

print("\nMATCHES WON")
print(matches_won(matches))

print(
    "\nTOSS IMPACT:",
    toss_impact(matches),
    "%"
)

# ===================================
# ADVANCED TEAM ANALYTICS
# ===================================

print("\nPHASE ANALYSIS")
print(
    phase_analysis(
        deliveries
    )
)

print("\nDEATH OVER SPECIALISTS")
print(
    death_over_specialists(
        deliveries
    ).head(10)
)

print("\nTEAM STRENGTH INDEX")
print(
    team_strength_index(
        deliveries
    )
)

# ===================================
# VENUE ANALYTICS
# ===================================

merged = merge_match_data(
    matches,
    deliveries
)

print("\nHIGHEST SCORING VENUES")
print(
    highest_scoring_venues(
        merged
    ).head(10)
)

print("\nVENUES WITH MOST SIXES")
print(
    venues_with_most_sixes(
        merged
    ).head(10)
)

# ===================================
# POWERPLAY ANALYTICS
# ===================================

print("\nPOWERPLAY RUNS")
print(
    powerplay_runs(
        deliveries
    )
)

print("\nDEATH OVER RUNS")
print(
    death_over_runs(
        deliveries
    )
)

# ===================================
# MATCH ANALYTICS
# ===================================

print("\nHIGHEST TEAM SCORES")
print(
    highest_team_scores(
        deliveries
    ).head(10)
)

# ===================================
# PIVOT TABLE ANALYTICS
# ===================================

print("\nBATTER VS TEAM")
print(
    batter_vs_team(
        deliveries
    ).head()
)

print("\nBOWLER VS TEAM")
print(
    bowler_vs_team(
        deliveries
    ).head()
)

print("\nPROJECT COMPLETED SUCCESSFULLY")