from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
data = pd.read_csv(BASE_DIR / "data" / "f1_teams_complete_full_names.csv")

comparison_columns = data.columns.tolist()

def compare_teams(team1, team2):
    team1_data = data[data['name'] == team1]
    team2_data = data[data['name'] == team2]

    if team1_data.empty or team2_data.empty:
        return "One or both teams not found in the dataset."

    comparison_results = {}
    for col in comparison_columns:
        if col != 'Team':
            comparison_results[col] = {
                team1: team1_data.iloc[0][col],
                team2: team2_data.iloc[0][col]
            }

    return comparison_results

if __name__ == "__main__":
    if isinstance(compare_teams("Mercedes", "Red Bull"), str):
        print("One or both teams not found in the dataset.")
    else:
        for col, values in compare_teams("Mercedes", "Red Bull").items():
            for team, value in values.items():
                print(f"{col} - {team}: {value}")
            print("")#new line for better readability