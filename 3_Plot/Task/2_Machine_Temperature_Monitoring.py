import matplotlib.pyplot as plt

# Data
hours = [9, 10, 11, 12, 13, 14, 15, 16, 17]
temperature = [65, 68, 72, 75, 79, 82, 85, 81, 76]

# Temperature threshold
threshold = 80

# Create figure
plt.figure(figsize=(10, 6))

# Plot temperature
plt.plot(
    hours,
    temperature,
    marker='o',
    linestyle='-',
    linewidth=2,
    color='#D64933',
    markersize=8,
    markerfacecolor='white',
    markeredgewidth=2,
    markeredgecolor='#D64933'
)

# Add threshold line
plt.axhline(
    y=threshold,
    color='red',
    linestyle='--',
    linewidth=2,
    label=f'Threshold: {threshold}°C'
)

# Title and labels
plt.title("Machine Temperature Monitoring", fontsize=16, fontweight='bold')
plt.xlabel("Hour of Day", fontsize=12)
plt.ylabel("Temperature (°C)", fontsize=12)

# Grid
plt.grid(True, linestyle='--', alpha=0.7)

# Legend
plt.legend()

# Highlight temperatures above threshold
for h, temp in zip(hours, temperature):
    if temp > threshold:
        plt.scatter(
            h,
            temp,
            color='red',
            s=100,
            zorder=5,
            marker='^',
            edgecolors='darkred',
            linewidth=2
        )
        
        plt.annotate(
            "Exceeded",
            xy=(h, temp),
            xytext=(h, temp + 5),
            ha='center',
            fontsize=9,
            color='red'
        )

# Adjust layout
plt.tight_layout()

# Show graph
plt.show()