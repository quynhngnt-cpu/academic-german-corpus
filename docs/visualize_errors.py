import csv

# Import libraries
import matplotlib.pyplot as plt
from pathlib import Path

# Define the output folder
output_folder = Path(__file__).parent / "figures"
output_folder.mkdir(exist_ok=True)

# Locate the statistical dataset
data_path = Path(__file__).resolve().parents[1] / "evaluation" / "error_summary.csv"

# Prepare storage for Figure 1
categories = []
frequencies = []

# Prepare storage for Figure 2
phenomena = []
counts = []

# Read the statistical dataset
with data_path.open("r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        label = row["category"]
        number = int(row["frequency"])

        # Collect data for Figure 1
        if row["analysis_type"] == "annotation_error":
            categories.append(label)
            frequencies.append(number)

        # Collect data for Figure 2
        elif row["analysis_type"] == "linguistic_phenomenon":
            phenomena.append(label)
            counts.append(number)

        else:
            raise ValueError(row["analysis_type"])

# Verify consistency between both analyses
n = sum(frequencies)

if not n or n != sum(counts):
    raise ValueError("Check the two totals in error_summary.csv")


# Create the figure
fig, ax = plt.subplots(figsize=(8, 5))

# Set dynamic title and scale
ax.set_title(f"Distribution of Annotation Issues (n = {n})")
ax.set_ylim(0, max(frequencies) * 1.2)

# Draw the bars
bars = ax.bar(
    categories,
    frequencies,
    color="#386A8C",
    width=0.6
)

# Display frequency above each bar
ax.bar_label(bars, padding=4)

# Add title and axis labels

ax.set_xlabel("Error category")
ax.set_ylabel("Number of occurrences")

# Improve readability
ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

# Remove unnecessary borders
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Adjust spacing
fig.tight_layout()

# Save the graph as a high-resolution image
fig.savefig(
    output_folder / "error_distribution.png",
    dpi=300,
    bbox_inches="tight"
)


# Figure 2: Linguistic phenomena

# Create a second figure
fig2, ax2 = plt.subplots(figsize=(11, 6))

# Draw horizontal bars
bars2 = ax2.barh(
    phenomena,
    counts,
    color="#386A8C",
    height=0.6
)

# Display frequencies
ax2.bar_label(bars2, padding=4)

# Place the largest category at the top
ax2.invert_yaxis()

# Add title and axis label
ax2.set_title(f"Distribution of Linguistic Phenomena (n = {n})")
ax2.set_xlabel("Number of occurrences")

# Improve readability
ax2.set_xlim(0, max(counts) * 1.2)
ax2.grid(axis="x", alpha=0.2)
ax2.set_axisbelow(True)

# Remove unnecessary borders
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

fig2.tight_layout()

# Save the second figure
fig2.savefig(
    output_folder / "linguistic_phenomena.png",
    dpi=300,
    bbox_inches="tight"
)

# Display the graph
plt.show()
