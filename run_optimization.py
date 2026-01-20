"""
Simple optimization runner
"""

from optimization.genetic_algorithm import main as ga_main

print("=" * 50)
print("Running Optimization for Assignment Report")
print("=" * 50)

# Run genetic algorithm optimization
ga_main()

print("\n" + "=" * 50)
print("OPTIMIZATION COMPLETE!")
print("=" * 50)
print("\nGenerated file: 'ga_optimization_results.png'")
print("\nYou can include this in your assignment report.")
print("It shows:")
print("1. GA convergence over generations")
print("2. Performance improvement after optimization")