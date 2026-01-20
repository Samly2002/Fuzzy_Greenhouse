"""
Run all scripts to generate complete report
"""

import subprocess
import sys
import time

def run_script(script_name, description):
    """Run a Python script"""
    print(f"\n{'='*60}")
    print(f"Running: {script_name}")
    print(f"Description: {description}")
    print(f"{'='*60}")

    try:
        start_time = time.time()

        result = subprocess.run(
            [sys.executable, script_name],
            capture_output=True,
            text=True,
            timeout=300  # 5 minutes timeout
        )

        elapsed = time.time() - start_time

        if result.stdout:
            # Print first few lines of output
            lines = result.stdout.strip().split('\n')
            for line in lines[:10]:  # Print first 10 lines
                if line.strip():
                    print(f"  {line}")
            if len(lines) > 10:
                print("  ... (output truncated)")

        if result.stderr:
            print(f"\nErrors/warnings:")
            print(result.stderr[:500])  # First 500 chars

        print(f"\nCompleted in {elapsed:.2f} seconds")
        return True

    except subprocess.TimeoutExpired:
        print(f"ERROR: {script_name} timed out after 5 minutes!")
        return False
    except Exception as e:
        print(f"ERROR running {script_name}: {e}")
        return False

def main():
    """Main function"""
    print("\n" + "="*60)
    print("FUZZY GREENHOUSE - COMPLETE REPORT GENERATION")
    print("="*60)

    print("\nThis will run all components to generate a complete report.")
    print("It may take a few minutes to complete.")

    response = input("\nDo you want to continue? (yes/no): ").strip().lower()

    if response not in ['yes', 'y']:
        print("\nCancelled.")
        return

    scripts = [
        ("simulations/adaptive_simulation.py",
         "Main simulation with Mamdani vs Sugeno comparison"),
        ("simulations/performance_test.py",
         "Performance evaluation with 20 random tests"),
        ("optimization/genetic_algorithm.py",
         "Genetic Algorithm optimization"),
    ]

    success_count = 0
    total_scripts = len(scripts)

    for script, description in scripts:
        success = run_script(script, description)
        if success:
            success_count += 1

    # Generate membership function plots
    print("\n" + "="*60)
    print("Generating membership function plots...")
    print("="*60)

    try:
        import matplotlib.pyplot as plt
        from controllers.mamdani_controller import MamdaniController
        from controllers.sugeno_controller import SugenoController

        # Mamdani membership
        mamdani = MamdaniController()
        fig = mamdani.plot_membership_functions()
        fig.suptitle('Mamdani Controller Membership Functions', fontsize=16)
        fig.savefig('mamdani_membership.png', dpi=300)
        plt.close(fig)
        print("✓ Mamdani membership functions saved")

        # Sugeno membership
        sugeno = SugenoController()
        fig, axes = plt.subplots(1, 2, figsize=(12, 4))
        sugeno.input_vars['temperature'].plot(axes[0])
        sugeno.input_vars['humidity'].plot(axes[1])
        fig.suptitle('Sugeno Controller Input Membership Functions', fontsize=16)
        fig.savefig('sugeno_membership.png', dpi=300)
        plt.close(fig)
        print("✓ Sugeno membership functions saved")

        success_count += 1

    except Exception as e:
        print(f"✗ Error generating membership plots: {e}")

    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"Successfully completed: {success_count}/{total_scripts + 1} tasks")

    if success_count == total_scripts + 1:
        print("\n✅ ALL TASKS COMPLETED SUCCESSFULLY!")
        print("\nGenerated report files:")
        print("  📊 simulation_results.png - Main simulation graphs")
        print("  📈 performance_comparison.png - Performance comparison")
        print("  🔧 ga_convergence.png - Genetic Algorithm optimization")
        print("  📐 mamdani_membership.png - Mamdani membership functions")
        print("  📐 sugeno_membership.png - Sugeno membership functions")
        print("\nYou can now include these in your final report!")
    else:
        print(f"\n⚠️  Some tasks failed: {success_count}/{total_scripts + 1} succeeded")
        print("Check the error messages above.")

    print("\n" + "="*60)

if __name__ == "__main__":
    main()