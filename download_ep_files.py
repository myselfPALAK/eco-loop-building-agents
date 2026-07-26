import urllib.request
import os

print("Downloading basic EnergyPlus Model (1ZoneUncontrolled.idf)...")
idf_url = "https://raw.githubusercontent.com/NREL/EnergyPlus/develop/testfiles/1ZoneUncontrolled.idf"
urllib.request.urlretrieve(idf_url, "model.idf")
print("Downloaded model.idf")

print("Downloading Weather File (Chicago TMY3)...")
epw_url = "https://raw.githubusercontent.com/NREL/EnergyPlus/develop/weather/USA_IL_Chicago-OHare.Intl.AP.725300_TMY3.epw"
urllib.request.urlretrieve(epw_url, "weather.epw")
print("Downloaded weather.epw")

print("\nFiles downloaded successfully. You can now run:")
print("python main.py --idf model.idf --epw weather.epw")
