#!/usr/bin/env python3
"""
LAB Counts Analysis: Sorghum Slurry vs Fermented Water
Visualization of Lactic Acid Bacteria growth over 72 hours
"""

import matplotlib.pyplot as plt
import numpy as np

# Data: LAB Counts (CFU/mL) over time
time_hours = np.array([0, 12, 24, 36, 48, 60, 72])

# LAB OGI data
lab_ogi_slurry = np.array([2.75e8, 4.45e8, 9.98e9, 1.39e10, 1.22e10, 9.98e9, 6.66e9])
lab_ogi_water = np.array([1.15e8, 2.80e8, 5.28e9, 7.76e9, 9.98e9, 6.66e9, 4.71e9])

# OGI A data
ogi_a_slurry = np.array([3.90e8, 5.00e8, 6.09e9, 7.76e9, 8.86e9, 9.98e9, 1.11e10])
ogi_a_water = np.array([2.25e8, 3.90e8, 5.28e9, 6.66e9, 8.31e9, 8.86e9, 9.98e9])

# OGI B data
ogi_b_slurry = np.array([6.10e8, 8.30e8, 9.96e9, 1.22e10, 1.33e10, 1.39e10, 1.55e10])
ogi_b_water = np.array([4.45e8, 5.55e8, 7.76e9, 9.96e9, 1.22e10, 1.33e10, 1.55e10])

# Create figure with subplots
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('LAB Counts During Fermentation: Sorghum Slurry vs Fermented Water',
             fontsize=16, fontweight='bold', y=0.995)

# Color scheme
slurry_color = '#2E86AB'  # Blue
water_color = '#A23B72'   # Purple

# Plot 1: All samples comparison
ax1 = axes[0, 0]
ax1.plot(time_hours, lab_ogi_slurry, 'o-', color=slurry_color, linewidth=2,
         markersize=8, label='LAB OGI (Slurry)', alpha=0.8)
ax1.plot(time_hours, lab_ogi_water, 's--', color=water_color, linewidth=2,
         markersize=8, label='LAB OGI (Water)', alpha=0.8)
ax1.plot(time_hours, ogi_a_slurry, '^-', color=slurry_color, linewidth=2,
         markersize=8, label='OGI A (Slurry)', alpha=0.6)
ax1.plot(time_hours, ogi_a_water, 'v--', color=water_color, linewidth=2,
         markersize=8, label='OGI A (Water)', alpha=0.6)
ax1.plot(time_hours, ogi_b_slurry, 'd-', color=slurry_color, linewidth=2,
         markersize=8, label='OGI B (Slurry)', alpha=0.4)
ax1.plot(time_hours, ogi_b_water, 'p--', color=water_color, linewidth=2,
         markersize=8, label='OGI B (Water)', alpha=0.4)
ax1.set_yscale('log')
ax1.set_xlabel('Time (hours)', fontsize=11, fontweight='bold')
ax1.set_ylabel('LAB Count (CFU/mL)', fontsize=11, fontweight='bold')
ax1.set_title('(A) All Samples Comparison', fontsize=12, fontweight='bold', loc='left')
ax1.legend(loc='best', fontsize=9, framealpha=0.9)
ax1.grid(True, alpha=0.3, linestyle='--')

# Plot 2: LAB OGI
ax2 = axes[0, 1]
ax2.plot(time_hours, lab_ogi_slurry, 'o-', color=slurry_color, linewidth=2.5,
         markersize=10, label='Slurry')
ax2.plot(time_hours, lab_ogi_water, 's-', color=water_color, linewidth=2.5,
         markersize=10, label='Water')
ax2.set_yscale('log')
ax2.set_xlabel('Time (hours)', fontsize=11, fontweight='bold')
ax2.set_ylabel('LAB Count (CFU/mL)', fontsize=11, fontweight='bold')
ax2.set_title('(B) LAB OGI', fontsize=12, fontweight='bold', loc='left')
ax2.legend(loc='best', fontsize=10, framealpha=0.9)
ax2.grid(True, alpha=0.3, linestyle='--')

# Plot 3: OGI A
ax3 = axes[1, 0]
ax3.plot(time_hours, ogi_a_slurry, 'o-', color=slurry_color, linewidth=2.5,
         markersize=10, label='Slurry')
ax3.plot(time_hours, ogi_a_water, 's-', color=water_color, linewidth=2.5,
         markersize=10, label='Water')
ax3.set_yscale('log')
ax3.set_xlabel('Time (hours)', fontsize=11, fontweight='bold')
ax3.set_ylabel('LAB Count (CFU/mL)', fontsize=11, fontweight='bold')
ax3.set_title('(C) OGI A', fontsize=12, fontweight='bold', loc='left')
ax3.legend(loc='best', fontsize=10, framealpha=0.9)
ax3.grid(True, alpha=0.3, linestyle='--')

# Plot 4: OGI B
ax4 = axes[1, 1]
ax4.plot(time_hours, ogi_b_slurry, 'o-', color=slurry_color, linewidth=2.5,
         markersize=10, label='Slurry')
ax4.plot(time_hours, ogi_b_water, 's-', color=water_color, linewidth=2.5,
         markersize=10, label='Water')
ax4.set_yscale('log')
ax4.set_xlabel('Time (hours)', fontsize=11, fontweight='bold')
ax4.set_ylabel('LAB Count (CFU/mL)', fontsize=11, fontweight='bold')
ax4.set_title('(D) OGI B', fontsize=12, fontweight='bold', loc='left')
ax4.legend(loc='best', fontsize=10, framealpha=0.9)
ax4.grid(True, alpha=0.3, linestyle='--')

plt.tight_layout()
plt.savefig('lab_fermentation_comparison.png', dpi=300, bbox_inches='tight')
print("Graph saved as 'lab_fermentation_comparison.png'")

# Calculate and print key statistics
print("\n" + "="*70)
print("FERMENTATION ANALYSIS SUMMARY")
print("="*70)

for name, slurry, water in [("LAB OGI", lab_ogi_slurry, lab_ogi_water),
                             ("OGI A", ogi_a_slurry, ogi_a_water),
                             ("OGI B", ogi_b_slurry, ogi_b_water)]:
    print(f"\n{name}:")
    print(f"  Peak Count (Slurry): {slurry.max():.2e} CFU/mL at {time_hours[slurry.argmax()]}h")
    print(f"  Peak Count (Water):  {water.max():.2e} CFU/mL at {time_hours[water.argmax()]}h")
    print(f"  Fold Increase (Slurry): {slurry.max()/slurry[0]:.1f}x")
    print(f"  Fold Increase (Water):  {water.max()/water[0]:.1f}x")
    print(f"  Final Count (Slurry): {slurry[-1]:.2e} CFU/mL")
    print(f"  Final Count (Water):  {water[-1]:.2e} CFU/mL")

print("\n" + "="*70)
print("Graph generated successfully!")
print("="*70)
