import matplotlib.pyplot as plt

# Data
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

total_products = [1200, 1350, 1280, 1500, 1600, 1550, 1700]
defective_products = [35, 42, 30, 55, 48, 60, 45]

# Create figure
plt.figure(figsize=(12, 7))

# Plot total production
plt.plot(
    days,
    total_products,
    marker='s',
    linestyle='-',
    linewidth=2.5,
    color='#2E86AB',
    markersize=8,
    markerfacecolor='white',
    markeredgewidth=2,
    markeredgecolor='#2E86AB',
    label='Total Production'
)

# Plot defective products
plt.plot(
    days,
    defective_products,
    marker='d',
    linestyle='--',
    linewidth=2.5,
    color='#D64933',
    markersize=8,
    markerfacecolor='white',
    markeredgewidth=2,
    markeredgecolor='#D64933',
    label='Defective Products'
)

# Title and labels
plt.title(
    "Production vs Defective Products Analysis",
    fontsize=16,
    fontweight='bold'
)

plt.xlabel("Day of Week", fontsize=12)
plt.ylabel("Number of Products", fontsize=12)

# Grid
plt.grid(True, linestyle='--', alpha=0.7)

# Legend
plt.legend(loc='upper left', fontsize=11)

# Find highest defective products
max_defect_idx = defective_products.index(max(defective_products))

# Highlight highest defect day
plt.annotate(
    f"Highest Defects: {max(defective_products)}",
    xy=(days[max_defect_idx], max(defective_products)),
    xytext=(days[max_defect_idx], max(defective_products) + 15),
    ha='center',
    fontsize=10,
    color='red',
    arrowprops=dict(
        arrowstyle='->',
        color='red'
    )
)

# Adjust layout
plt.tight_layout()

# Show graph
plt.show()