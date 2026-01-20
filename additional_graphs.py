# additional_graphs.py - More graphs for report
import numpy as np
import matplotlib.pyplot as plt
from controllers.mamdani_controller import MamdaniGreenhouseController

print("Generating Additional Graphs for Report...")
print("=" * 60)

def create_membership_function_graph():
    """Create graph showing fuzzy membership functions"""
    print("Creating Membership Function Graph...")

    controller = MamdaniGreenhouseController('Tomato', 'Vegetative')

    # Create figure
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))

    # Plot Temperature Error MFs
    x_temp = np.arange(-10, 11, 0.1)
    mf_names = ['very_cold', 'cold', 'optimal', 'warm', 'very_hot']
    colors = ['blue', 'lightblue', 'green', 'orange', 'red']

    for i, (name, color) in enumerate(zip(mf_names, colors)):
        if name == 'very_cold':
            mf = np.maximum(0, np.minimum(1, (x_temp + 10)/(5) * (x_temp <= -5)))
        elif name == 'cold':
            mf = np.maximum(0, 1 - abs(x_temp + 4)/4)
            mf = np.where((x_temp >= -8) & (x_temp <= 0), mf, 0)
        elif name == 'optimal':
            mf = np.maximum(0, 1 - abs(x_temp)/2)
            mf = np.where((x_temp >= -2) & (x_temp <= 2), mf, 0)
        elif name == 'warm':
            mf = np.maximum(0, 1 - abs(x_temp - 4)/4)
            mf = np.where((x_temp >= 0) & (x_temp <= 8), mf, 0)
        else:  # very_hot
            mf = np.maximum(0, np.minimum(1, (x_temp - 5)/5 * (x_temp >= 5)))

        axes[0, 0].plot(x_temp, mf, color=color, linewidth=2, label=name.replace('_', ' ').title())

    axes[0, 0].set_xlabel('Temperature Error (°C)')
    axes[0, 0].set_ylabel('Membership Degree')
    axes[0, 0].set_title('Temperature Error Membership Functions')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)

    # Plot Humidity Error MFs
    x_humid = np.arange(-30, 31, 0.1)
    mf_names = ['very_dry', 'dry', 'optimal', 'humid', 'very_humid']
    colors = ['brown', 'orange', 'green', 'lightblue', 'darkblue']

    for i, (name, color) in enumerate(zip(mf_names, colors)):
        if name == 'very_dry':
            mf = np.maximum(0, np.minimum(1, (x_humid + 30)/(15) * (x_humid <= -15)))
        elif name == 'dry':
            mf = np.maximum(0, 1 - abs(x_humid + 10)/10)
            mf = np.where((x_humid >= -20) & (x_humid <= 0), mf, 0)
        elif name == 'optimal':
            mf = np.maximum(0, 1 - abs(x_humid)/5)
            mf = np.where((x_humid >= -5) & (x_humid <= 5), mf, 0)
        elif name == 'humid':
            mf = np.maximum(0, 1 - abs(x_humid - 10)/10)
            mf = np.where((x_humid >= 0) & (x_humid <= 20), mf, 0)
        else:  # very_humid
            mf = np.maximum(0, np.minimum(1, (x_humid - 15)/15 * (x_humid >= 15)))

        axes[0, 1].plot(x_humid, mf, color=color, linewidth=2, label=name.replace('_', ' ').title())

    axes[0, 1].set_xlabel('Humidity Error (%)')
    axes[0, 1].set_ylabel('Membership Degree')
    axes[0, 1].set_title('Humidity Error Membership Functions')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)

    # Plot Output MFs
    x_output = np.arange(0, 101, 0.1)
    mf_names = ['off', 'low', 'medium', 'high']
    colors = ['gray', 'yellow', 'orange', 'red']

    for i, (name, color) in enumerate(zip(mf_names, colors)):
        if name == 'off':
            mf = np.maximum(0, 1 - x_output/20)
            mf = np.where(x_output <= 20, mf, 0)
        elif name == 'low':
            mf = np.maximum(0, 1 - abs(x_output - 30)/20)
            mf = np.where((x_output >= 10) & (x_output <= 50), mf, 0)
        elif name == 'medium':
            mf = np.maximum(0, 1 - abs(x_output - 60)/20)
            mf = np.where((x_output >= 40) & (x_output <= 80), mf, 0)
        else:  # high
            mf = np.maximum(0, (x_output - 70)/30)
            mf = np.where(x_output >= 70, mf, 0)

        axes[0, 2].plot(x_output, mf, color=color, linewidth=2, label=name.title())

    axes[0, 2].set_xlabel('Output Power (%)')
    axes[0, 2].set_ylabel('Membership Degree')
    axes[0, 2].set_title('Output Membership Functions')
    axes[0, 2].legend()
    axes[0, 2].grid(True, alpha=0.3)

    # Show example fuzzy inference
    axes[1, 0].axis('off')
    axes[1, 0].text(0.5, 0.5,
                    'Example Fuzzy Rule:\n\n'
                    'IF Temperature is Cold\n'
                    'AND Humidity is Dry\n'
                    'THEN Heater is Medium\n'
                    'AND Mister is Medium\n\n'
                    'This rule activates when:\n'
                    '• Temp error = -4°C to 0°C\n'
                    '• Humid error = -20% to 0%\n'
                    'Result: Moderate heating\n'
                    'and misting action',
                    ha='center', va='center', fontsize=12,
                    bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.5))

    # Show rule matrix
    axes[1, 1].axis('off')
    rules_text = (
        'Fuzzy Rule Matrix (Sample):\n\n'
        'Temp\\Humid | Very Dry | Dry     | Optimal | Humid   | Very Humid\n'
        '------------|----------|---------|---------|---------|-----------\n'
        'Very Cold  | H: High   | H: High  | H: High  | H: High  | H: High\n'
        '           | M: High   | M: Med   | M: Off   | M: Off   | M: Off\n'
        'Cold       | H: Med    | H: Med   | H: Med   | H: Low   | H: Low\n'
        '           | M: Med    | M: Med   | M: Off   | M: Off   | M: Off\n'
        'Optimal    | H: Off    | H: Off   | H: Off   | H: Off   | H: Off\n'
        '           | M: High   | M: Med   | M: Off   | M: Off   | M: Off\n'
        'Warm       | H: Off    | H: Off   | H: Off   | H: Off   | H: Off\n'
        '           | M: High   | M: Med   | M: Off   | M: Off   | M: Off\n'
        'Very Hot   | H: Off    | H: Off   | H: Off   | H: Off   | H: Off\n'
        '           | M: High   | M: High  | M: Med   | M: Off   | M: Off\n\n'
        'H = Heater, M = Mister'
    )
    axes[1, 1].text(0.5, 0.5, rules_text, ha='center', va='center',
                    fontsize=9, family='monospace',
                    bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.5))

    # Show defuzzification example
    x = np.arange(0, 101, 0.1)
    # Simulate aggregated output
    mf1 = np.maximum(0, 1 - abs(x - 40)/20) * 0.6  # Rule 1 contribution
    mf2 = np.maximum(0, 1 - abs(x - 60)/20) * 0.4  # Rule 2 contribution
    aggregated = np.maximum(mf1, mf2)

    axes[1, 2].plot(x, mf1, 'b--', alpha=0.5, label='Rule 1 Output')
    axes[1, 2].plot(x, mf2, 'g--', alpha=0.5, label='Rule 2 Output')
    axes[1, 2].fill_between(x, 0, aggregated, alpha=0.3, color='red', label='Aggregated')

    # Calculate centroid (defuzzification)
    centroid = np.sum(x * aggregated) / np.sum(aggregated)
    axes[1, 2].axvline(x=centroid, color='red', linestyle='-', linewidth=2, label=f'Centroid: {centroid:.1f}%')

    axes[1, 2].set_xlabel('Output Value')
    axes[1, 2].set_ylabel('Membership Degree')
    axes[1, 2].set_title('Defuzzification Example (Centroid Method)')
    axes[1, 2].legend()
    axes[1, 2].grid(True, alpha=0.3)

    plt.suptitle('Fuzzy Logic System Components', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('fuzzy_system_components.png', dpi=300, bbox_inches='tight')
    plt.show()

    print("✓ Membership function graph saved as 'fuzzy_system_components.png'")

def create_plant_comparison_graph():
    """Create graph comparing different plants"""
    print("\nCreating Plant Comparison Graph...")

    plants = ['Tomato', 'Lettuce', 'Orchid']
    stages = ['Seedling', 'Vegetative', 'Flowering']

    # Collect data
    data = []

    for plant in plants:
        for stage in stages:
            controller = MamdaniGreenhouseController(plant, stage)

            # Test at standard condition
            result = controller.compute(20, 50)

            data.append({
                'plant': plant,
                'stage': stage,
                'temp_setpoint': controller.temp_setpoint,
                'humid_setpoint': controller.humid_setpoint,
                'heater': result['heater'],
                'mister': result['mister'],
                'fan': result.get('fan', 0)
            })

    # Create figure
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # Plot 1: Temperature setpoints
    for i, plant in enumerate(plants):
        plant_data = [d for d in data if d['plant'] == plant]
        stages_order = ['Seedling', 'Vegetative', 'Flowering']
        temps = [next((d['temp_setpoint'] for d in plant_data if d['stage'] == stage), 0)
                 for stage in stages_order]

        axes[0, 0].plot(stages_order, temps, 'o-', linewidth=2, markersize=8, label=plant)

    axes[0, 0].set_xlabel('Growth Stage')
    axes[0, 0].set_ylabel('Temperature Setpoint (°C)')
    axes[0, 0].set_title('Temperature Requirements by Plant and Stage')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)

    # Plot 2: Humidity setpoints
    for i, plant in enumerate(plants):
        plant_data = [d for d in data if d['plant'] == plant]
        stages_order = ['Seedling', 'Vegetative', 'Flowering']
        humids = [next((d['humid_setpoint'] for d in plant_data if d['stage'] == stage), 0)
                  for stage in stages_order]

        axes[0, 1].plot(stages_order, humids, 'o-', linewidth=2, markersize=8, label=plant)

    axes[0, 1].set_xlabel('Growth Stage')
    axes[0, 1].set_ylabel('Humidity Setpoint (%)')
    axes[0, 1].set_title('Humidity Requirements by Plant and Stage')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)

    # Plot 3: Control response at 20°C, 50% humidity
    x = np.arange(len(plants))
    width = 0.25

    for j, stage in enumerate(stages):
        stage_data = [d for d in data if d['stage'] == stage]
        heaters = [d['heater'] for d in stage_data]
        misters = [d['mister'] for d in stage_data]

        axes[1, 0].bar(x + j*width - width, heaters, width, label=f'{stage} - Heater', alpha=0.7)
        axes[1, 0].bar(x + j*width, misters, width, label=f'{stage} - Mister', alpha=0.7)

    axes[1, 0].set_xlabel('Plant Type')
    axes[1, 0].set_ylabel('Control Output (%)')
    axes[1, 0].set_title('Controller Response at 20°C, 50% Humidity')
    axes[1, 0].set_xticks(x + width/2)
    axes[1, 0].set_xticklabels(plants)
    axes[1, 0].legend(ncol=3)
    axes[1, 0].grid(True, alpha=0.3)

    # Plot 4: Temperature-Humidity requirements scatter
    for plant in plants:
        plant_data = [d for d in data if d['plant'] == plant]
        temps = [d['temp_setpoint'] for d in plant_data]
        humids = [d['humid_setpoint'] for d in plant_data]

        scatter = axes[1, 1].scatter(temps, humids, s=100, alpha=0.7, label=plant)

        # Add stage labels
        for d in plant_data:
            axes[1, 1].annotate(d['stage'][0],  # First letter of stage
                                (d['temp_setpoint'], d['humid_setpoint']),
                                textcoords="offset points",
                                xytext=(0,10),
                                ha='center', fontsize=8, fontweight='bold')

    axes[1, 1].set_xlabel('Temperature Setpoint (°C)')
    axes[1, 1].set_ylabel('Humidity Setpoint (%)')
    axes[1, 1].set_title('Climate Requirements: All Plants & Stages')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)

    plt.suptitle('Multi-Plant Adaptive Fuzzy Control Analysis', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('plant_comparison_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

    print("✓ Plant comparison graph saved as 'plant_comparison_analysis.png'")

def main():
    """Main function to generate all graphs"""
    print("\nGenerating graphs for your assignment report...")
    print("This will create 2 comprehensive figures.")

    create_membership_function_graph()
    create_plant_comparison_graph()

    print("\n" + "=" * 60)
    print("GRAPH GENERATION COMPLETE!")
    print("=" * 60)
    print("\nFiles created for your report:")
    print("1. fuzzy_system_components.png - Shows membership functions and fuzzy logic")
    print("2. plant_comparison_analysis.png - Compares different plants and stages")
    print("3. simulation_report_*.png - Main simulation results (from previous step)")
    print("\nAdd these to your assignment report with captions.")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")