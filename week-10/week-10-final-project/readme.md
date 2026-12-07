# Country Population Comparison Tool

## API
I used the REST Countries API (https://restcountries.com)

## How to Run
Install requests:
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
The program asks you to enter two countries, then it shows the population of each country and the difference between them. If a country isn't found, it prints "Country not found."