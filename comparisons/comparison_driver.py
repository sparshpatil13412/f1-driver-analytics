from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
data = pd.read_csv(BASE_DIR / "data" / "F1Drivers_Dataset.csv")

comparison_columns = data.columns.tolist()

def compare_drivers(driver1, driver2):
    driver1_data = data[data['Driver'] == driver1]
    driver2_data = data[data['Driver'] == driver2]

    if driver1_data.empty or driver2_data.empty:
        return "One or both drivers not found in the dataset."

    comparison_results = {}
    for col in comparison_columns:
        if col != 'Driver':
            comparison_results[col] = {
                driver1: driver1_data.iloc[0][col],
                driver2: driver2_data.iloc[0][col]
            }

    return comparison_results

if __name__ == "__main__":
    if isinstance(compare_drivers("Lewis Hamilton", "Sebastian Vettel"), str):
        print("One or both drivers not found in the dataset.")
    else:
        for col, values in compare_drivers("Lewis Hamilton", "Sebastian Vettel").items():
            if col == 'Champion':
                break  # Skip the 'Champion' column
            for driver, value in values.items():
                print(f"{col} - {driver}: {value}")
            print("")#new line for better readability