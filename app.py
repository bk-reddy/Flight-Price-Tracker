
import streamlit as st
import pandas as pd
import sqlite3
from datetime import date

st.set_page_config(
    page_title="Flight Price Tracker",
    page_icon="✈️",
    layout="wide"
)

conn = sqlite3.connect("flights.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS flights (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        departure TEXT,
        destination TEXT,
        airline TEXT,
        travel_date TEXT,
        price REAL,
        recorded_date TEXT
    )
""")

conn.commit()

st.title("Flight Price Tracker")
st.write("Save, track and compare flight prices.")
st.caption("Prices are entered manually in USD and are not live fares.")

st.header("Add a Flight")

with st.form("flight_form", clear_on_submit=True):

    col1, col2 = st.columns(2)

    with col1:
        departure = st.text_input("Departure Airport").upper().strip()
        airline = st.text_input("Airline").strip()

    with col2:
        destination = st.text_input("Destination Airport").upper().strip()
        travel_date = st.date_input(
            "Travel Date",
            min_value=date.today()
        )

    price = st.number_input(
        "Ticket Price ($)",
        min_value=0.0,
        step=1.0
    )

    submitted = st.form_submit_button("Save Flight")

    if submitted:

        if (len(departure) != 3 or
                not departure.isalpha() or
                len(destination) != 3 or
                not destination.isalpha()):
            st.error("Enter valid three-letter airport codes.")

        elif departure == destination:
            st.error("Departure and destination must be different.")

        elif not airline or price <= 0:
            st.error("Please complete all fields correctly.")

        else:
            cursor.execute("""
                INSERT INTO flights
                (departure, destination, airline,
                travel_date, price, recorded_date)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                departure,
                destination,
                airline,
                str(travel_date),
                price,
                str(date.today())
            ))

            conn.commit()
            st.success("Flight saved successfully!")

flights = pd.read_sql_query(
    "SELECT * FROM flights ORDER BY price ASC",
    conn
)

if not flights.empty:

    flights["route"] = (
        flights["departure"] + " to " +
        flights["destination"]
    )

    st.sidebar.header("Flight Filters")

    routes = sorted(flights["route"].unique())

    selected_route = st.sidebar.selectbox(
        "Select Route",
        routes
    )

    filtered = flights[
        flights["route"] == selected_route
    ]

    travel_dates = sorted(
        filtered["travel_date"].unique()
    )

    selected_date = st.sidebar.selectbox(
        "Select Travel Date",
        travel_dates
    )

    filtered = filtered[
        filtered["travel_date"] == selected_date
    ]

    airlines = ["All Airlines"] + sorted(
        filtered["airline"].unique().tolist()
    )

    selected_airline = st.sidebar.selectbox(
        "Select Airline",
        airlines
    )

    if selected_airline != "All Airlines":
        filtered = filtered[
            filtered["airline"] == selected_airline
        ]

    filtered = filtered.sort_values("price")

    st.header("Flight Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Saved Flights",
        len(filtered)
    )

    col2.metric(
        "Lowest Price",
        f"${filtered['price'].min():.2f}"
    )

    col3.metric(
        "Average Price",
        f"${filtered['price'].mean():.2f}"
    )

    col4.metric(
        "Highest Price",
        f"${filtered['price'].max():.2f}"
    )

    st.header("Saved Flights")

    display_flights = filtered[[
        "id",
        "departure",
        "destination",
        "airline",
        "travel_date",
        "price",
        "recorded_date"
    ]].rename(columns={
        "id": "ID",
        "departure": "Departure",
        "destination": "Destination",
        "airline": "Airline",
        "travel_date": "Travel Date",
        "price": "Price ($)",
        "recorded_date": "Recorded Date"
    })

    st.dataframe(
        display_flights,
        hide_index=True,
        use_container_width=True
    )

    cheapest = filtered.iloc[0]

    st.header("Cheapest Recorded Flight")

    st.success(
        f"{cheapest['airline']} | "
        f"{cheapest['departure']} to "
        f"{cheapest['destination']} | "
        f"${cheapest['price']:.2f}"
    )

    st.header("Airline Price Comparison")

    airline_prices = filtered.groupby(
        "airline"
    )["price"].min()

    st.bar_chart(airline_prices)

    st.header("Price History")

    history = filtered.groupby(
        ["recorded_date", "airline"]
    )["price"].min().reset_index()

    history_chart = history.pivot(
        index="recorded_date",
        columns="airline",
        values="price"
    )

    history_chart = history_chart.sort_index()

    st.line_chart(history_chart)

    st.caption(
        "Record prices on different days to see "
        "how prices change over time."
    )

    st.header("Download Flight Records")

    csv = display_flights.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="flight_prices.csv",
        mime="text/csv"
    )

    st.header("Delete a Flight")

    flight_options = {}

    for index, flight in filtered.iterrows():
        label = (
            f"ID {flight['id']} | "
            f"{flight['airline']} | "
            f"${flight['price']:.2f} | "
            f"{flight['travel_date']}"
        )

        flight_options[label] = int(flight["id"])

    selected_flight = st.selectbox(
        "Select a flight to delete",
        list(flight_options.keys())
    )

    if st.button("Delete Flight"):
        cursor.execute(
            "DELETE FROM flights WHERE id = ?",
            (flight_options[selected_flight],)
        )

        conn.commit()
        conn.close()
        st.rerun()

else:
    st.info("No flights saved. Add a flight to get started.")

conn.close()

st.divider()
st.caption(
    "Developed by Kancharla Bansith Reddy | "
    "Python Personal Project"
)
