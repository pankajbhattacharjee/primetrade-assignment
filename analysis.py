import pandas as pd
import matplotlib.pyplot as plt


trader_data = pd.read_csv("trader_data.csv")
sentiment_data = pd.read_csv("fear_greed.csv")


trader_data['date'] = pd.to_datetime(trader_data['time']).dt.date
sentiment_data['Date'] = pd.to_datetime(sentiment_data['Date']).dt.date


merged = trader_data.merge(sentiment_data, left_on='date', right_on='Date')


result = merged.groupby('Classification')['closedPnL'].mean()

print("Average PnL by Sentiment:")
print(result)


result.plot(kind='bar', title='PnL vs Sentiment')
plt.show()