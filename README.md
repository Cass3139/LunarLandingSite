# Lunar Landing Site Visualization and Evaluation Tool
NOTICE : This project was originally made during the 2026 NASA Space Apps Challenge hackaton.

This project aims to give a helpfull tool to quickly visualize and evaluate different landing location on the south pole of the moon for the Artemis II mission. It uses both Skyfield and LOLA Topography data to create a 3D visulization and an evaluation score of the landing conditions based on location and time.

## Installation
To install, simply download and extract one of the available builds. You simply need to run the LunarLandingVisualizationApp.exe to launch the app. (Windows defender will likely give a warning, you simply need to allow execution)

## Requirements
* Windows 11 
* A recent version of python

## Features 
- 3D Visualization of the choosen landing location using DEM maps, with the ability to move around and explore the terrain (usually available terrain is around 15-40km)
- Ability to choose time of landing to affect both lighting and evaluation of the location
- Realistic lighting, sun direction and shadows of craters based one date (still in progress, lighting is approximate but sun position is accurate) 
- An evaluation of the conditions for a landing site at a specific time. The evaluation is based on 3 variables : 
    - Lighting : Score based on the irradiance of the Sun at precise coordinates on the Moon to evaluate the solar panel power potential.
    - Topology : Score based on the average slope around the landing site to account for the site itself and surrounding mountains and/or craters.
    - Communication status (bool) : Whether or not the Earth is in the sky at the site at this time, allowing for a direct line of communication.

The program currently only includes informations for 3 landing sites (but there is plan to add more) : 
* Connecting Ridge 
* Shackleton rim 
* Haworth

## Preview
Main menu
![alt text](PreviewImages/mainmenu.png)

Visualization
![alt text](PreviewImages/image-1.png)
![alt text](PreviewImages/image-2.png)

## Specifications
The unity project is in version 6000.3.28f1 and uses pyinstaller to transform the python code in an executable with all the dependecies. It's the .exe that is launched from unity during runtime.
Python code uses Skyfield to calculate lunar and solar positions.
The DEM data for each site was transformed from GeoTiffs to Unity Terrain data using GDAL and slop calculations still use the GeoTiff slope files from the LOLA Topography data.

## Notice
This project is for educationnal and science vulgarisation only. Data accuraty is not guaranteed and should not be used for critical applications.

Original contributors : 
Cassandre Poirier, Jules Dumoulin, Brianna Masas Balcazar

## Sources
All the data for the landing sies were taken from this product : https://pgda.gsfc.nasa.gov/products/78
Reference : 
Barker, M.K., et al. (2021), Improved LOLA Elevation Maps for South Pole Landing Sites: Error Estimates and Their Impact on Illumination Conditions, Planetary & Space Science, Volume 203, 1 September 2021, 105119,  doi:10.1016/j.pss.2020.105119.

Main menu image taken from ACT Lunar/LROC quickmap : https://quickmap.lroc.im-ldi.com/

