import pandas as pd
import matplotlib.pyplot as plt
import pvlib


def model_photovoltaic_system():
    """
    This function models a complete photovoltaic system for a specific location and time,
    then plots the resulting power generation curve and calculates the total energy produced.
    """

    # Location: Stuttgart, Germany
    location = pvlib.location.Location(
        latitude=48.7758,
        longitude=9.1829,
        tz="Europe/Berlin",
        altitude=245,
        name="Stuttgart",
    )
    times = pd.date_range(
        start="2025-07-22 00:00:00",
        end="2025-07-22 23:59:59",
        freq="10min",
        tz=location.tz,
    )

    weather = location.get_clearsky(times)

    # Load module and inverter databases from the System Advisor Model (SAM)
    sandia_modules = pvlib.pvsystem.retrieve_sam("SandiaMod")
    cec_inverters = pvlib.pvsystem.retrieve_sam("CECInverter")

    # Select a specific module and inverter
    module = sandia_modules["Canadian_Solar_CS6X_300M__2013_"]
    inverter = cec_inverters["SMA_America__SB5000TL_US_22__240V_"]
    system_config = {
        "modules_per_string": 10,
        "strings_per_inverter": 1,
    }


    system = pvlib.pvsystem.PVSystem(
        module_parameters=module,
        inverter_parameters=inverter,
        surface_tilt=35,  # 35-degree tilt
        surface_azimuth=180,  # 180 degrees is due South
        **system_config,
    )


    mc = pvlib.modelchain.ModelChain(
        system=system, location=location, aoi_model="physical", spectral_model="no_loss"
    )

    mc.run_model(weather)

    results_ac = mc.results.ac


    plt.figure(figsize=(12, 6))
    results_ac.plot()

    peak_power_kw = (module.pdc0 * system_config["modules_per_string"]) / 1000
    plt.title(
        f"Estimated AC Power Generation in Stuttgart ({peak_power_kw:.1f} kWp System)"
    )
    plt.ylabel("AC Power (Watts)")
    plt.xlabel("Time of Day (2025-07-22)")
    plt.grid(True, linestyle="--", alpha=0.7)
    plt.tight_layout()
    plt.show()

  
    total_energy_kwh = results_ac.sum() / (60 / 10) / 1000

    print("-" * 50)
    print(f"PV System Details:")
    print(f"  - Location: {location.name}")
    print(f"  - System Peak Power: {peak_power_kw:.2f} kWp")
    print(f"  - Module: {module.name}")
    print(f"  - Inverter: {inverter.name}")
    print("\nResults for a clear day (2025-07-22):")
    print(f"  - Peak AC Power Output: {results_ac.max():.2f} W")
    print(f"  - Total Estimated Energy Production: {total_energy_kwh:.2f} kWh")
    print("-" * 50)


if __name__ == "__main__":
    model_photovoltaic_system()
