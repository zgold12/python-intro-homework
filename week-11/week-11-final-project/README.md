# Country Population Comparison Tool

## API
I used the REST Countries API (https://restcountries.com)

## How to Run
Install the required packages:
```
pip install -r requirements.txt
```
Set your API key:
```
export RESTCOUNTRIES_API_KEY="your_key_here"
```
(On Windows use `set RESTCOUNTRIES_API_KEY=your_key_here`)

Run the program:
```
python main.py
```

## What It Does
The program asks how many countries you want to compare, then asks you to enter each one. It gets each country's population and saves a pie chart as `population-pie-chart.png`. If a country isn't found, it prints "Could not find" and leaves that country out of the chart.

## Visualization
The pie chart shows how the total population of Mexico, Canada, and the United States is split between the three countries.

Takeaway: The United States has about 66% of the total population, Mexico about 26%, and Canada only about 8%.

Why a pie chart: It's an easy way to show each country's share of a total.

Video demo link: https://drive.google.com/file/d/1yoA4tEY5SLcx1yxdQMvFg-hLfVL3C5Lm/view?usp=drive_link 