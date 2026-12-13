# Oil spill Monitor Project

Geospatial analysis and interactive mapping of oil spill hotspots and potential environmental risk areas across 

**GeoDev Lab Africa, Cohort One.** Gaxton Okobah


## Datasets 

- oilspill data
- State Boundaries

## Timeline in view
2015 to 2025

## The Question

Which areas in Nigeria's South South region have the highest concentration of oil spill incidents, and where are the potential environmental risk hotspots?

## Why it Matters

Although oil spill incidents are recorded across the region, simply mapping individual spill locations does not clearly show where incidents are concentrated or which areas may require greater attention. With spatial analysis we can:

- Identify oil spill hotspot
- Examine their distribution across the states and LGAs
- determine whether areas with frequent incidents overlap with settlements and environmentally sensitive features.


## Features of Focus on the Datasets

Point locations of recorded oil spill incidents, including:

- Incident date
- Latitude and longitude
- State
- LGA
- Oil spill cause
- Estimated quantity spilled
- Estimated spill area
- Company/operator
- Type of facility
- Contaminant
- Spill-area habitat

## Required South South State boundaries

Polygon boundaries for:
- Akwa Ibom
- Bayelsa
- Cross River
- Delta
- Edo
- Rivers

## Week 2

### Upload of Dataset to solve the above problem statement

Click here to `git commit` download the data [oilspill dataset](https://github.com/elgaxton/geodev-lab-project/blob/main/oil_spill_master.csv)

### Features of the Dataset

|DATASET |FEATURE TYPE |FEATURE COUNT |FILE FORMAT| SOURCE
|---|---|---|---|---|
|Oilspill Data |Points |9,929 | CSV |[OilspillMonitor](https://oilspillmitor.ng)
|State Boundaries |Polygons| 37 | SHAPE FILE|[GRID 3](https://grid3.org)

## Week 3

CRS Choosen: EPSG:32632 - WGS 84 / UTM zone 32N - Reason for my choice is simply because the oil spill dataset point features all came out well after Reprojection

### Quality Checks
1. What is the coodinate reference system?
   Coordinate System: The coordinate system was EPSG:4326 - WGS 84 which I reprojected to EPSG:32632 - WGS 84 / UTM zone 32N

2. Are there empty or null values? Yes, there are some null values, which will have to be handled as we progress further in this learning journey
3. Are there duplicate values? No duplicate values
4. Does the geometry look valid? Yes. the Geometric system looks valid.
5. Does the coverage include your study area of is it halfway? Yes, the coverage includes my total area of study, South-South Region of Nigeria

What was clipped was the point data features of the spill coordinates. It was clipped to the the State boundaries shapefiles of the Area of Study (South-South Region).


![Just the Map](https://github.com/elgaxton/geodev-lab-project/blob/main/Area%20of%20Study%20Clipped.PNG)

[Geopackage of Study Area](https://github.com/elgaxton/geodev-lab-project/blob/main/SouthSouth_oilspill%20points.gpkg)
- 
## Week 4

Question: WHAT SETTLEMENTS ARE WITHIN 200 METERS OF OIL SPILL LOCATIONS IN SOUTH SOUTH STATES FROM 2015 TO 2025?

Spatial Analysis Carried out as follows:
1. Buffer
2. Intersection
3. Union
4. Joint Attributes

Findings: 61, 506 Settlements out of 1,091,710  settlements  fall within  200M of Oil Spill Locations in the South South States of Nigeria


![Map of Settlements within 200 Meters of Oil Spill Locations in South South States](https://github.com/elgaxton/geodev-lab-project/blob/main/South%20South%20Settlements%20within%20200M%20%20of%20Oil%20Spill%20Locations.png)

## Month 2: Preparation of Environment, Python Intro

## Week 5:

- I Set up Python, Vs Code and Terminal. I also ran a Python file, hello.py

[Python file](https://github.com/elgaxton/geodev-lab-project/blob/main/hello.py)

![Screenshot of Python Environment](https://github.com/elgaxton/geodev-lab-project/blob/main/Python.png)

## Week 6
I learnt the Following:
-Installation of Pandas, Geopandas modules
- Understanding pyproject.toml, uv.lock files
- Using terminal on Powershell and on VS code
- Read CSV files and viewing the Dataframes
- Reading GeoJson files and viewing the Geodataframes
- How to increase the font of the Terminal

![SCreenshot of Check.py](https://github.com/elgaxton/geodev-lab-project/blob/main/Week6.png)

[uv.lock](https://github.com/elgaxton/geodev-lab-project/blob/main/uv.lock)

[pyproject.toml](https://github.com/elgaxton/geodev-lab-project/blob/main/pyproject.toml)

[Check.py](https://github.com/elgaxton/geodev-lab-project/blob/main/check.py)

## Week 7
The most important week in learning how to code

Six Concepts learnt this week are:
- The  List
- The Variable
- The Loop
- The Type
- The Condition
- The Function
  
Uploaded files:

![Screenshot analyse.py](https://github.com/elgaxton/geodev-lab-project/blob/main/Week7.png)

[wards csv file ](https://github.com/elgaxton/geodev-lab-project/blob/main/wards.csv)

[python file](https://github.com/elgaxton/geodev-lab-project/blob/main/analyse.py)

## Week 8

inspect_data.py summarises the "estimatedquantity" and "quantityrecovered" from the csv file "oil_spill_master.csv"

![Week 8 Sceenshot](https://github.com/elgaxton/geodev-lab-project/blob/main/Week8.png)

[Week 8 Inspect_data.py](https://github.com/elgaxton/geodev-lab-project/blob/main/inspect_data.py)

## Week 9
Refactored python file summarizing week 8 inspect_data.py into three functions thereby making file cleaner and easier to debug
and make corrections.

#### Key Learning Outcomes for This Month

Throughout this month's tasks, I have gained a better understanding of several fundamental Python concepts and practical applications. 
Some of the key things I have learned include:

- Successfully installing **uv** using Windows PowerShell.
- Learning how to execute Python scripts from the command line using **uv**.
- Understanding how to load and read CSV files directly into Python without relying on the Pandas module.
- Understanding the purpose of `encoding='utf-8-sig'` when reading CSV files.
- Gaining a better understanding of how Python functions work, including the need to call a function before it executes and produces a result.
- Continuing to explore and deepen my understanding of functions, as I am still working towards fully grasping the concept.
- Understanding the difference between `print()` and `return`, and how each works within a Python program.
- Successfully summarising my CSV dataset by refactoring my code while maintaining the same output as the `Week 8 inspect_data.py` file.
- A refactored code is supposed to have same result as the previous file which is being refactored

Overall, this month's exercises have helped strengthen my understanding of Python fundamentals, particularly file handling, functions, code refactoring, 
and executing Python scripts from the command line. I look forward to building on these concepts in the next weeks and Months.

Thank you for the good work so far

![Week 9 Screenshot](https://github.com/elgaxton/geodev-lab-project/blob/main/Week09.png)
[Week 9 summary.py Python file](https://github.com/elgaxton/geodev-lab-project/blob/main/summary.py)

## Month 3: Geospatial Python Authomation
- Week 10: Loaded Geopandas, joined and mapped my layer in code
- Week 11: CRS and Spatial Operations. Reprojected to EPSG:32631 and measured facility reach
- Week 12: Rasters with Rasterio: Calculaing NVDI and Zonal Statistics
- Week 13: Batch Processing with error handling and logs
- Week 14: GIS Analysis Pipeline in Python Raw Data to Map