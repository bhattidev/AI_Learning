import matplotlib.pyplot as plt

# Data
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
production = [1200, 1350, 1280, 1500, 1600, 1550, 1700]


# Plot production trend
plt.plot(
    days,
    production,
    marker='o',
    linestyle='-',
    linewidth=2,
    color='#2E86AB',
    markersize=8,
    markerfacecolor='white',
    markeredgewidth=2,
    markeredgecolor='#2E86AB'
)

# Title and labels
plt.title("Weekly Production Trend", fontsize=16, fontweight='bold')
plt.xlabel("Day of Week", fontsize=12)
plt.ylabel("Production Output (units)", fontsize=12)

# Grid
plt.grid(True, linestyle='--', alpha=0.7)

# Find highest production
max_idx = production.index(max(production))

# Highlight highest production
plt.annotate(
    f"Highest: {max(production)} units",
    xy=(days[max_idx], max(production)),
    xytext=(days[max_idx], max(production) + 80),
    ha='center',
    fontsize=10,
    arrowprops=dict(arrowstyle='->', color='red')
)

# Adjust layout
plt.tight_layout()

# Display graph
plt.show()