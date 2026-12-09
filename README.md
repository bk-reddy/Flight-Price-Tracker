
# Flight Price Tracker

## Overview

Flight Price Tracker is a Python web application that allows users to manually record, track and compare flight prices across different airlines and travel dates.

The application uses Streamlit for the user interface and SQLite to store flight records.

## Features

- Add and save flight records
- Filter flights by route, date and airline
- Identify the cheapest recorded flight
- Calculate minimum, maximum and average prices
- Display airline price comparison charts
- Track price history
- Download flight records as a CSV file
- Delete saved flight records

## Technologies Used

- Python
- Streamlit
- Pandas
- SQLite

## Installation

Clone the repository:

```bash
git clone https://github.com/bk-reddy/Flight-Price-Tracker.git
```

Open the project folder:

```bash
cd Flight-Price-Tracker
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## How It Works

Users enter departure and destination airports, airline names, travel dates and ticket prices. The application saves this information in a local SQLite database and provides tools to compare and analyze recorded prices.

## Limitations

Flight prices are entered manually. The application does not retrieve live flight prices or require an external API.

## Author

Kancharla Bansith Reddy

Computer Science Student at UMBC

## Project Status

Completed personal project.

## Application Screenshot

![Flight Price Tracker](screenshot.png)
