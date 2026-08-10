import pvlib
import pandas as pd
import matplotlib.pyplot as plt
from pvlib.iotools import get_pvgis_tmy


latitude = 48.7758 
longitude = 9.1829
tz = "Europe/Berlin"
site = pvlib.location.Location(latitude, longitude, tz=tz, altitude=216)

times = pd.date_range("2025-01-01", "2025-01-02", freq="1h", tz=tz)

cs = site.get_clearsky(times)  # GHI, DNI, DHI

# Get module & inverter from SAM database
sandia_modules = pvlib.pvsystem.retrieve_sam("SandiaMod")  # Huge module database
cec_inverters = pvlib.pvsystem.retrieve_sam("cecinverter")
print(list(sandia_modules.keys())[:20])
module = sandia_modules["Canadian_Solar_CS5P_220M___2009_"]
inverter = cec_inverters["ABB__MICRO_0_25_I_OUTD_US_208__208V_"]

# System definition
system = pvlib.pvsystem.PVSystem(
    surface_tilt=30,
    surface_azimuth=180,
    module_parameters=module,
    inverter_parameters=inverter,
)


solpos = site.get_solarposition(times)
poa = system.get_irradiance(
    solpos["apparent_zenith"], solpos["azimuth"], cs["dni"], cs["ghi"], cs["dhi"]
)

weather = get_pvgis_tmy(latitude=48.7758, longitude=9.1829)
print(weather)
temps = pvlib.temperature.sapm_cell(poa["poa_global"], cs["temp_air"], cs["wind_speed"])

dc = system.pvwatts_dc(poa["poa_global"], temps)
ac = system.pvwatts_ac(dc)
results = pd.DataFrame(
    {"GHI": cs["ghi"], "POA": poa["poa_global"], "DC Power (W)": dc, "AC Power (W)": ac}
)

print(results.head())


daily_energy = results["AC Power (W)"].sum() / 1000  # kWh
print(f"Daily Energy: {daily_energy:.2f} kWh")


results[["GHI", "POA", "AC Power (W)"]].plot()
plt.ylabel("W/m² or W")
plt.title("PV System Simulation")
plt.show()
