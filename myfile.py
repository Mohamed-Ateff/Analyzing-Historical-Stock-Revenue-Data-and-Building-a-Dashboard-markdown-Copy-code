# Import libraries
import yfinance as yf
import pandas as pd
import requests
from bs4 import BeautifulSoup
from plotly.subplots import make_subplots
import plotly.graph_objects as go

# ----------------------------
# Step 1: Download Tesla stock data
# ----------------------------
tesla = yf.Ticker("TSLA")
tesla_stock_data = tesla.history(period="max")
tesla_stock_data.reset_index(inplace=True)
tesla_stock_data.head()

# ----------------------------
# Step 2: Scrape Tesla revenue data
# ----------------------------
url_tesla = "https://www.macrotrends.net/stocks/charts/TSLA/tesla/revenue"
html_tesla = requests.get(url_tesla).text
soup_tesla = BeautifulSoup(html_tesla, "html.parser")

tesla_revenue = pd.read_html(str(soup_tesla), match="Tesla Quarterly Revenue")[0]
tesla_revenue.columns = ["Date", "Revenue"]
tesla_revenue["Revenue"] = tesla_revenue["Revenue"].replace('[\$,]', '', regex=True)
tesla_revenue["Revenue"] = tesla_revenue["Revenue"].replace('', '0')
tesla_revenue["Revenue"] = pd.to_numeric(tesla_revenue["Revenue"])
tesla_revenue = tesla_revenue[tesla_revenue["Revenue"] > 0]
tesla_revenue.head()

# ----------------------------
# Step 3: Download GameStop stock data
# ----------------------------
gme = yf.Ticker("GME")
gme_stock_data = gme.history(period="max")
gme_stock_data.reset_index(inplace=True)
gme_stock_data.head()

# ----------------------------
# Step 4: Scrape GameStop revenue data
# ----------------------------
url_gme = "https://www.macrotrends.net/stocks/charts/GME/gamestop/revenue"
html_gme = requests.get(url_gme).text
soup_gme = BeautifulSoup(html_gme, "html.parser")

gme_revenue = pd.read_html(str(soup_gme), match="GameStop Quarterly Revenue")[0]
gme_revenue.columns = ["Date", "Revenue"]
gme_revenue["Revenue"] = gme_revenue["Revenue"].replace('[\$,]', '', regex=True)
gme_revenue["Revenue"] = gme_revenue["Revenue"].replace('', '0')
gme_revenue["Revenue"] = pd.to_numeric(gme_revenue["Revenue"])
gme_revenue = gme_revenue[gme_revenue["Revenue"] > 0]
gme_revenue.head()

# ----------------------------
# Step 5: Function to plot stock price & revenue
# ----------------------------
def make_graph(stock_data, revenue_data, title):
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                        subplot_titles=("Historical Share Price", "Historical Revenue"),
                        vertical_spacing=0.3)

    fig.add_trace(
        go.Scatter(x=stock_data['Date'], y=stock_data['Close'], name="Share Price"),
        row=1, col=1
    )

    fig.add_trace(
        go.Scatter(x=revenue_data['Date'], y=revenue_data['Revenue'], name="Revenue"),
        row=2, col=1
    )

    fig.update_xaxes(title_text="Date", row=1, col=1)
    fig.update_xaxes(title_text="Date", row=2, col=1)
    fig.update_yaxes(title_text="Price (USD)", row=1, col=1)
    fig.update_yaxes(title_text="Revenue (Millions USD)", row=2, col=1)

    fig.update_layout(title=title, showlegend=False, height=800)
    fig.show()

# ----------------------------
# Step 6: Build Dashboards
# ----------------------------
make_graph(tesla_stock_data, tesla_revenue, "Tesla Stock Price & Revenue")
make_graph(gme_stock_data, gme_revenue, "GameStop Stock Price & Revenue")
