from sys import path
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot

    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])
    # Create first line of best fit
    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_for_prediction = range(df['Year'].min(), 2051)
    sea_level_for_plot = intercept + slope * years_for_prediction
    plt.plot(years_for_prediction, sea_level_for_plot, 'r', label='First Line of Best Fit')

    # Create second line of best fit
    df = df[df['Year'] >= 2000]
    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_for_prediction = range(df['Year'].min(), 2051)
    sea_level_for_plot = intercept + slope * years_for_prediction
    plt.plot(years_for_prediction, sea_level_for_plot, 'r', label='Second Line of Best Fit')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()