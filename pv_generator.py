import pvlib
from pvlib.modelchain import ModelChain
from pvlib.location import Location
from pvlib.pvsystem import PVSystem
from pvlib.temperature import TEMPERATURE_MODEL_PARAMETERS
from meteostat import Hourly, Point
from pvlib.forecast import GFS

import pandas as pd
import matplotlib.pyplot as plt
import datetime


location = Location(
    latitude=48.781897405298906,
    longitude=9.171880581310152,
    tz="Europe/Berlin",
    altitude=80,
    name="Uni Stuttgart Bibliothek",
)
sandia_module = pvlib.pvsystem.retrieve_sam("SandiaMod")
cec_inverter = pvlib.pvsystem.retrieve_sam("CECInverter")
module = sandia_module["Canadian_Solar_CS5P_220M___2009_"]
# inverter = cec_inverter["ABB__MICRO_0_25_I_OUTD_US_208__208V_"]
inverter = cec_inverter["ABB__PVI_5000_OUTD_US__240V_"]
temperature_parameters = TEMPERATURE_MODEL_PARAMETERS["sapm"]["open_rack_glass_glass"]
system = PVSystem(
    surface_tilt=30,
    surface_azimuth=180,
    module_parameters=module,
    inverter_parameters=inverter,
    temperature_model_parameters=temperature_parameters,
    modules_per_string=14,  # panels in series for V
    strings_per_inverter=5,  # parallel strings affecting I
)  # default azimuth 180 degrees east of north
modelchain = ModelChain(system, location)
times = pd.date_range(
    start="2025-10-01", end="2025-10-02", freq="1min", tz=location.tz
)  # frequency in which we get data - 1 min
clear_sky = location.get_clearsky(times)

clear_sky.plot(
    figsize=(16, 9)
)  # irradiance data - ghi: total irradiance, dni : the irradiance in our given location module, diffuse hi: irradiance by reflection from surrounding objects
plt.show()

modelchain.run_model(clear_sky)
modelchain.results.ac.plot(figsize=(16, 9))  # AC output of the PV module (W)
plt.show()


# tmy provides hourly weather data - much more realistic behaviour
"""poa_data_2025, meta, input = pvlib.iotools.get_pvgis_hourly(
    latitude=48.781897405298906,
    longitude=9.171880581310152,
    start=2003,
    end=2005,
    raddatabase="PVGIS-SARAH2",  # radiation database for Europe
    components=True,
    surface_tilt=30,
    surface_azimuth=180,
    outputformat="json",
    usehorizon=True,
    userhorizon=None,
    pvcalculation=False,
    peakpower=None,
    pvtechchoice="crystSi",
    mountingplace="free",
    loss=0,
    trackingtype=0,
    optimal_surface_tilt=False,
    optimalangles=False,
    url="https://re.jrc.ec.europa.eu/api/v5_2/",
    map_variables=True,
    timeout=30,
)"""
# print(poa_data_2025)
