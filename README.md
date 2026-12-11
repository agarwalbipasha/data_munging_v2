# Data Munging Calculator

A small Python utility that streams whitespace-delimited `.dat` files and returns the row label with the smallest absolute difference between two numeric columns.

5 classes has been created, one in each file:
1. DataExtractor class - which only extracts data. 
2. DataAnalyzer class - which only calculates the min diff. 
3. Calculator class - which initializes the two classes above and executes.
4. Football and Weather classes to be inherited from Calculator.

## Requirements 

- Python 3.8+
- Standard library only (no third-party packages)

## Usage

```python

weather = Weather()
print(weather.min_temp_spread())

football = Football()
print(football.min_goal_difference())
```
