## Project-MA719-Programming-for-Data-Scientists
## Penguin Body Mass Analysis

### Project Overview
The project uses Python to analyse Penguins dataset. It investigates differences in body mass between male and female penguins and explores how body mass varies across different penguin species. The project also explores differences in average body mass between Adelie, Chinstrap and Gentoo penguins.

### Research Question
**Do male penguins weigh more than female penguins, and if so, by how much?**

### Dataset
The project uses the Penguins dataset, which contains information about penguin species, island, bill measurements, flipper length, body mass and sex.
The dataset was provided by professor. File (`penguins.csv`) is included in this repository so that analysis can be carried out without downloading data again.

### Analysis and Findings
The analysis includes:
- Loading and inspecting dataset.
- Checking its shape, information, descriptive statistics and missing values.
- Calculating average body mass by sex.
- Comparing average body mass across penguin species.
- Identifying species with highest average body mass.
- Creating charts to visualise results.

#### Main Findings
The results show that male penguins have a higher average body mass than female penguins.
- Female average body mass: approximately 3,831 grams.
- Male average body mass: approximately 4,513 grams.
- Difference: approximately 682 grams.

The Gentoo penguins have the highest average body mass among the three species, at approximately 5,121 grams.
These findings are based on the available records with non-missing body mass and sex values where relevant.

### Functions
The project includes five user-defined functions in `analysis_functions.py`:
1. `calculate_mean()` – Calculates the mean of a list of values.
2. `calculate_difference()` – Calculates the difference between two values.
3. `calculate_species_average()` – Calculates average body mass for each penguin species.
4. `compare_sex_average()` – Compares average body mass between male and female penguins.
5. `find_heaviest_species()` – Identifies the species with the highest average body mass.

Each function includes a docstring and is used in the analysis notebook.

### Visualisations
The project include three charts:
- Average body mass of male and female penguins.
- Average body mass across penguin species.
- Average body mass by species and sex.

### Testing
Project includes `test_analysis.py` which contains seven pytest tests covering the five user-defined functions.
The tests include normal cases and an edge case involving an empty list.

### Repository Files
| File | Description |
|---|---|
| `penguin_analysis.ipynb` | Main data analysis notebook |
| `penguins.csv` | Dataset used in the analysis |
| `analysis_functions.py` | User-defined Python functions |
| `test_analysis.py` | Pytest tests |
| `README.md` | Project documentation |

### Tools and Libraries
- Python
- Pandas
- Matplotlib
- Pytest
- Google Colab
- GitHub

The analysis indicates that male penguins have a higher average body mass than female penguins in the dataset. It also shows that Gentoo penguins have the highest average body mass among the three species. The project demonstrates how Python can be used to load, analyse, test and visualise a real-world dataset.
