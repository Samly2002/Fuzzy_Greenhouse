# simple_simulation.py - Complete simulation with graphs for report
import numpy as np
import matplotlib.pyplot as plt
from controllers.mamdani_controller import MamdaniGreenhouseController
import json
from datetime import datetime

print("=" * 70)
print("GREENHOUSE FUZZY CONTROL SIMULATION")
print("For Final Year Assignment Report")
print("=" * 70)

class GreenhouseSimulation:
    def __init__(self, plant_type='Tomato', growth_stage='Vegetative'):
        self.controller = MamdaniGreenhouseController(plant_type, growth_stage)
        self.plant = plant_type
        self.stage = growth_stage

        # Initial conditions
        self.temperature = 20.0
        self.humidity = 50.0

        # Simulation data storage
        self.time_data = []
        self.temp_data = []
        self.humid_data = []
        self.heater_data = []
        self.mister_data = []
        self.fan_data = []

        print(f"\nSimulation Parameters:")
        print(f"  Plant: {plant_type}")
        print(f"  Growth Stage: {growth_stage}")
        print(f"  Target Temperature: {self.controller.temp_setpoint}°C")
        print(f"  Target Humidity: {self.controller.humid_setpoint}%")

    def simulate_hour(self, hour, external_conditions):
        """Simulate one hour (60 minutes)"""
        external_temp, external_humid, sunlight = external_conditions

        for minute in range(60):
            # Time in minutes
            current_time = hour * 60 + minute

            # External influence (varies within the hour)
            temp_influence = external_temp + np.sin(2 * np.pi * minute / 60) * 2
            humid_influence = external_humid + np.cos(2 * np.pi * minute / 60) * 5

            # Update current conditions with external influence
            self.temperature += (temp_influence - self.temperature) * 0.02
            self.humidity += (humid_influence - self.humidity) * 0.03

            # Add some random noise (real-world variation)
            self.temperature += np.random.normal(0, 0.1)
            self.humidity += np.random.normal(0, 0.2)

            # Get fuzzy control outputs
            control = self.controller.compute(self.temperature, self.humidity)

            # Apply control actions
            heater_effect = control['heater'] * 0.015
            mister_effect = control['mister'] * 0.025
            fan_effect = control.get('fan', 0) * 0.01

            self.temperature += heater_effect - fan_effect * 0.3
            self.humidity += mister_effect - fan_effect * 0.2

            # Natural processes
            self.temperature -= 0.005  # Natural cooling
            self.humidity -= 0.01      # Natural drying

            # Store data
            self.time_data.append(current_time)
            self.temp_data.append(self.temperature)
            self.humid_data.append(self.humidity)
            self.heater_data.append(control['heater'])
            self.mister_data.append(control['mister'])
            self.fan_data.append(control.get('fan', 0))

    def simulate_24_hours(self):
        """Simulate a full 24-hour cycle"""
        print("\nSimulating 24-hour cycle...")

        # Define day/night cycle conditions
        hours_24 = [
            # Hour, External Temp, External Humidity, Sunlight
            (0, 15, 60, 0),    # Midnight - cool, moderate humidity, no sun
            (1, 14, 65, 0),
            (2, 13, 70, 0),
            (3, 12, 75, 0),
            (4, 11, 80, 0),
            (5, 10, 85, 10),   # Dawn - cool, high humidity, low sun
            (6, 12, 80, 30),
            (7, 15, 75, 50),
            (8, 18, 70, 70),   # Morning - warming up
            (9, 22, 65, 80),
            (10, 25, 60, 90),  # Mid-day - warm, moderate humidity
            (11, 28, 55, 100),
            (12, 30, 50, 100), # Peak afternoon - hot, dry
            (13, 32, 45, 95),
            (14, 31, 50, 85),
            (15, 29, 55, 70),  # Late afternoon
            (16, 26, 60, 50),
            (17, 23, 65, 30),
            (18, 20, 70, 10),  # Evening
            (19, 18, 75, 0),
            (20, 17, 80, 0),
            (21, 16, 85, 0),
            (22, 15, 80, 0),
            (23, 14, 75, 0)    # Night
        ]

        for hour, temp, humid, light in hours_24:
            print(f"  Hour {hour:2d}: External={temp}°C, {humid}% humidity")
            self.simulate_hour(hour, (temp, humid, light))

        print(f"✓ Simulation complete: {len(self.time_data)} data points collected")

    def calculate_performance(self):
        """Calculate performance metrics"""
        # Calculate errors
        temp_errors = [abs(temp - self.controller.temp_setpoint) for temp in self.temp_data]
        humid_errors = [abs(humid - self.controller.humid_setpoint) for humid in self.humid_data]

        # Find settling time (when error stays below threshold for 30+ minutes)
        settling_time = None
        threshold = 1.0  # ±1°C and ±2% tolerance

        for i in range(len(self.time_data) - 30):
            window_temp_errors = temp_errors[i:i+30]
            window_humid_errors = humid_errors[i:i+30]

            if (all(e <= threshold for e in window_temp_errors) and
                    all(e <= threshold * 2 for e in window_humid_errors)):
                settling_time = self.time_data[i]
                break

        if settling_time is None:
            settling_time = self.time_data[-1]

        metrics = {
            'avg_temp_error': np.mean(temp_errors),
            'avg_humid_error': np.mean(humid_errors),
            'max_temp_error': np.max(temp_errors),
            'max_humid_error': np.max(humid_errors),
            'settling_time_minutes': settling_time,
            'settling_time_hours': settling_time / 60,
            'energy_consumption': sum(self.heater_data) / 1000 + sum(self.mister_data) / 1000,
            'control_stability': 10 - np.std(self.heater_data) / 10  # Higher is better
        }

        return metrics

    def create_report_graphs(self):
        """Create comprehensive graphs for the report"""
        print("\nGenerating report graphs...")

        # Create figure with 6 subplots
        fig = plt.figure(figsize=(16, 12))

        # Plot 1: Temperature Control (Main Result)
        ax1 = plt.subplot(3, 2, 1)
        ax1.plot(np.array(self.time_data)/60, self.temp_data, 'r-', linewidth=2, label='Actual Temperature')
        ax1.axhline(y=self.controller.temp_setpoint, color='r', linestyle='--', linewidth=1.5, label='Target Temperature')
        ax1.fill_between(np.array(self.time_data)/60,
                         self.controller.temp_setpoint - 1,
                         self.controller.temp_setpoint + 1,
                         alpha=0.1, color='red', label='Acceptable Range (±1°C)')
        ax1.set_xlabel('Time (hours)')
        ax1.set_ylabel('Temperature (°C)')
        ax1.set_title(f'Temperature Control: {self.plant} ({self.stage})', fontweight='bold')
        ax1.legend(loc='upper right')
        ax1.grid(True, alpha=0.3)
        ax1.set_xlim(0, 24)

        # Plot 2: Humidity Control
        ax2 = plt.subplot(3, 2, 2)
        ax2.plot(np.array(self.time_data)/60, self.humid_data, 'b-', linewidth=2, label='Actual Humidity')
        ax2.axhline(y=self.controller.humid_setpoint, color='b', linestyle='--', linewidth=1.5, label='Target Humidity')
        ax2.fill_between(np.array(self.time_data)/60,
                         self.controller.humid_setpoint - 5,
                         self.controller.humid_setpoint + 5,
                         alpha=0.1, color='blue', label='Acceptable Range (±5%)')
        ax2.set_xlabel('Time (hours)')
        ax2.set_ylabel('Humidity (%)')
        ax2.set_title(f'Humidity Control: {self.plant} ({self.stage})', fontweight='bold')
        ax2.legend(loc='upper right')
        ax2.grid(True, alpha=0.3)
        ax2.set_xlim(0, 24)

        # Plot 3: Control Actions (Stacked Area)
        ax3 = plt.subplot(3, 2, 3)
        time_hours = np.array(self.time_data) / 60
        ax3.fill_between(time_hours, 0, self.heater_data, alpha=0.6, color='red', label='Heater')
        ax3.fill_between(time_hours, self.heater_data,
                         np.array(self.heater_data) + np.array(self.mister_data),
                         alpha=0.6, color='blue', label='Mister')
        ax3.fill_between(time_hours,
                         np.array(self.heater_data) + np.array(self.mister_data),
                         np.array(self.heater_data) + np.array(self.mister_data) + np.array(self.fan_data),
                         alpha=0.6, color='green', label='Fan')
        ax3.set_xlabel('Time (hours)')
        ax3.set_ylabel('Control Output (%)')
        ax3.set_title('Control Actions Over Time', fontweight='bold')
        ax3.legend(loc='upper right')
        ax3.grid(True, alpha=0.3)
        ax3.set_xlim(0, 24)
        ax3.set_ylim(0, 150)

        # Plot 4: Error Analysis
        ax4 = plt.subplot(3, 2, 4)
        temp_errors = [abs(t - self.controller.temp_setpoint) for t in self.temp_data]
        humid_errors = [abs(h - self.controller.humid_setpoint) for h in self.humid_data]

        ax4.plot(time_hours, temp_errors, 'r-', alpha=0.7, label='Temperature Error')
        ax4.plot(time_hours, humid_errors, 'b-', alpha=0.7, label='Humidity Error')
        ax4.axhline(y=1.0, color='r', linestyle=':', alpha=0.5, label='Temp Threshold')
        ax4.axhline(y=5.0, color='b', linestyle=':', alpha=0.5, label='Humid Threshold')
        ax4.fill_between(time_hours, 0, temp_errors, alpha=0.2, color='red')
        ax4.fill_between(time_hours, 0, humid_errors, alpha=0.2, color='blue')
        ax4.set_xlabel('Time (hours)')
        ax4.set_ylabel('Absolute Error')
        ax4.set_title('Control Error Analysis', fontweight='bold')
        ax4.legend(loc='upper right')
        ax4.grid(True, alpha=0.3)
        ax4.set_xlim(0, 24)

        # Plot 5: Phase Plot (Temperature vs Humidity)
        ax5 = plt.subplot(3, 2, 5)
        scatter = ax5.scatter(self.temp_data, self.humid_data,
                              c=time_hours, cmap='viridis', alpha=0.6, s=10)
        ax5.axvline(x=self.controller.temp_setpoint, color='r', linestyle='--', alpha=0.5)
        ax5.axhline(y=self.controller.humid_setpoint, color='b', linestyle='--', alpha=0.5)
        ax5.set_xlabel('Temperature (°C)')
        ax5.set_ylabel('Humidity (%)')
        ax5.set_title('Phase Plot: Temperature vs Humidity', fontweight='bold')
        ax5.grid(True, alpha=0.3)

        # Add target zone rectangle
        from matplotlib.patches import Rectangle
        target_zone = Rectangle((self.controller.temp_setpoint - 1, self.controller.humid_setpoint - 5),
                                2, 10, linewidth=1, edgecolor='green',
                                facecolor='green', alpha=0.1, label='Target Zone')
        ax5.add_patch(target_zone)
        ax5.legend(['Setpoint', 'Target Zone'], loc='upper right')

        # Add colorbar for time
        cbar = plt.colorbar(scatter, ax=ax5)
        cbar.set_label('Time (hours)')

        # Plot 6: Performance Summary
        ax6 = plt.subplot(3, 2, 6)
        metrics = self.calculate_performance()

        performance_data = [
            metrics['avg_temp_error'],
            metrics['avg_humid_error'],
            metrics['settling_time_hours'],
            min(10, metrics['control_stability'])
        ]

        labels = ['Avg Temp Error (°C)', 'Avg Humid Error (%)',
                  'Settling Time (hours)', 'Stability Score']
        colors = ['red', 'blue', 'orange', 'green']

        bars = ax6.bar(labels, performance_data, color=colors, alpha=0.7)
        ax6.set_ylabel('Value')
        ax6.set_title('Performance Metrics Summary', fontweight='bold')
        ax6.grid(True, alpha=0.3, axis='y')

        # Add value labels on bars
        for bar, val in zip(bars, performance_data):
            height = bar.get_height()
            ax6.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                     f'{val:.2f}', ha='center', va='bottom', fontsize=9)

        # Adjust layout
        plt.suptitle(f'Fuzzy Greenhouse Control Simulation Report\n{self.plant} - {self.stage} Stage',
                     fontsize=16, fontweight='bold', y=0.98)
        plt.tight_layout(rect=[0, 0.03, 1, 0.95])

        # Save high-resolution image for report
        filename = f"simulation_report_{self.plant}_{self.stage}.png"
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        plt.show()

        print(f"✓ Report graphs saved as '{filename}'")
        return metrics

    def save_simulation_data(self):
        """Save simulation data to JSON file"""
        data = {
            'simulation_info': {
                'plant': self.plant,
                'stage': self.stage,
                'target_temperature': self.controller.temp_setpoint,
                'target_humidity': self.controller.humid_setpoint,
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'data_points': len(self.time_data)
            },
            'performance_metrics': self.calculate_performance(),
            'time_series': {
                'time_minutes': self.time_data,
                'temperature': self.temp_data,
                'humidity': self.humid_data,
                'heater_output': self.heater_data,
                'mister_output': self.mister_data,
                'fan_output': self.fan_data
            }
        }

        filename = f"simulation_data_{self.plant}_{self.stage}.json"
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)

        print(f"✓ Simulation data saved as '{filename}'")
        return data

def run_complete_simulation():
    """Run the complete simulation for report"""
    print("\n" + "=" * 70)
    print("RUNNING COMPLETE SIMULATION FOR ASSIGNMENT REPORT")
    print("=" * 70)

    # Ask user for simulation parameters
    print("\nSelect Plant Type for Simulation:")
    print("1. Tomato (Recommended - shows all features)")
    print("2. Lettuce")
    print("3. Orchid")

    choice = input("Enter choice (1-3, default 1): ").strip()

    plants = {'1': 'Tomato', '2': 'Lettuce', '3': 'Orchid'}
    plant = plants.get(choice, 'Tomato')

    print(f"\nSelect Growth Stage for {plant}:")
    print("1. Seedling")
    print("2. Vegetative (Recommended)")
    print("3. Flowering")

    choice = input("Enter choice (1-3, default 2): ").strip()

    stages = {'1': 'Seedling', '2': 'Vegetative', '3': 'Flowering'}
    stage = stages.get(choice, 'Vegetative')

    # Create and run simulation
    print(f"\nInitializing simulation for {plant} ({stage})...")
    simulation = GreenhouseSimulation(plant, stage)

    # Run 24-hour simulation
    simulation.simulate_24_hours()

    # Calculate performance metrics
    metrics = simulation.calculate_performance()

    print("\n" + "=" * 70)
    print("SIMULATION RESULTS")
    print("=" * 70)

    print(f"\nPerformance Metrics for {plant} ({stage}):")
    print(f"  Average Temperature Error: {metrics['avg_temp_error']:.2f}°C")
    print(f"  Average Humidity Error: {metrics['avg_humid_error']:.2f}%")
    print(f"  Maximum Temperature Error: {metrics['max_temp_error']:.2f}°C")
    print(f"  Maximum Humidity Error: {metrics['max_humid_error']:.2f}%")
    print(f"  Settling Time: {metrics['settling_time_minutes']:.0f} minutes "
          f"({metrics['settling_time_hours']:.1f} hours)")
    print(f"  Energy Consumption: {metrics['energy_consumption']:.1f} units")
    print(f"  Control Stability Score: {metrics['control_stability']:.1f}/10")

    # Generate graphs
    print("\nGenerating graphs for your report...")
    simulation.create_report_graphs()

    # Save data
    simulation.save_simulation_data()

    print("\n" + "=" * 70)
    print("SIMULATION COMPLETE!")
    print("=" * 70)
    print("\nFiles generated for your report:")
    print(f"  1. simulation_report_{plant}_{stage}.png - Main graphs")
    print(f"  2. simulation_data_{plant}_{stage}.json - Raw data")
    print(f"\nYou can add these images to your assignment report.")
    print("The graphs show:")
    print("  • Temperature and humidity control performance")
    print("  • Fuzzy controller outputs (heater, mister, fan)")
    print("  • Error analysis and phase plot")
    print("  • Performance metrics summary")

if __name__ == "__main__":
    run_complete_simulation()
    input("\nPress Enter to exit...")