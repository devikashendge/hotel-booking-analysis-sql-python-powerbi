"""
Project: Hotel Booking Data Analysis
Author: Devika Shendge
Tools: Python (Pandas, Matplotlib)
Description:
This script performs data cleaning, exploratory data analysis (EDA),
feature engineering, and insight generation on hotel booking data
to understand cancellation behavior, pricing trends, and customer segments.
"""

# =====================================================
# 1. Import Libraries
# =====================================================
import pandas as pd
import matplotlib.pyplot as plt
import warnings

warnings.filterwarnings("ignore")

# =====================================================
# 2. Load Dataset
# =====================================================
df = pd.read_csv("hotel.csv")

# =====================================================
# 3. Initial Data Understanding
# =====================================================
print("Dataset Shape:", df.shape)
print("\nData Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# =====================================================
# 4. Data Cleaning
# =====================================================

# Drop columns with high missing values or PII
df.drop(
    ['company', 'agent', 'email', 'name', 'phone-number', 'credit_card'],
    axis=1,
    inplace=True
)

# Drop remaining missing values
df.dropna(inplace=True)

# Remove duplicates if any
df.drop_duplicates(inplace=True)

print("\nAfter Cleaning Shape:", df.shape)

# =====================================================
# 5. Feature Engineering
# =====================================================

# Convert date column
df['reservation_status_date'] = pd.to_datetime(df['reservation_status_date'])

# Cancellation flag (already present but standardized)
df['is_canceled'] = df['is_canceled'].astype(int)

# Create ADR bands for analysis
df['adr_band'] = pd.cut(
    df['adr'],
    bins=[0, 100, 200, 500, df['adr'].max()],
    labels=['Low', 'Medium', 'High', 'Very High']
)

# =====================================================
# 6. Key Metrics
# =====================================================

# Overall cancellation rate
cancellation_rate = df['is_canceled'].mean() * 100
print(f"\nOverall Cancellation Rate: {cancellation_rate:.2f}%")

# Cancellation rate by hotel type
hotel_cancel = (
    df.groupby('hotel')['is_canceled']
    .mean()
    .sort_values(ascending=False) * 100
)
print("\nCancellation Rate by Hotel Type:")
print(hotel_cancel)

# =====================================================
# 7. Market Segment Analysis
# =====================================================

market_segment_cancel = (
    df.groupby('market_segment')['is_canceled']
    .mean()
    .sort_values(ascending=False) * 100
)

print("\nCancellation Rate by Market Segment:")
print(market_segment_cancel)

# =====================================================
# 8. ADR vs Cancellation Analysis
# =====================================================

adr_cancel = (
    df.groupby('adr_band')['is_canceled']
    .mean() * 100
)

print("\nCancellation Rate by ADR Band:")
print(adr_cancel)

# =====================================================
# 9. Time Series Analysis
# =====================================================

adr_trend = (
    df.groupby('reservation_status_date')[['adr', 'is_canceled']]
    .mean()
    .reset_index()
)

# =====================================================
# 10. Visualization (Optional for script use)
# =====================================================

plt.figure(figsize=(12, 5))
plt.plot(adr_trend['reservation_status_date'], adr_trend['adr'])
plt.title("Average Daily Rate Trend Over Time")
plt.xlabel("Date")
plt.ylabel("ADR")
plt.tight_layout()
plt.show()

# =====================================================
# 11. Output Dataset for Power BI
# =====================================================

final_df = df[
    [
        'hotel',
        'arrival_date_year',
        'arrival_date_month',
        'market_segment',
        'adr',
        'adr_band',
        'is_canceled',
        'reservation_status_date'
    ]
]

final_df.to_csv("hotel_booking_cleaned.csv", index=False)

print("\nCleaned dataset exported as hotel_booking_cleaned.csv")

# =====================================================
# 12. Key Insights Summary
# =====================================================
"""
Key Findings:
1. City hotels show higher cancellation rates than resort hotels.
2. Online TA and Groups segments contribute most to cancellations.
3. Higher ADR bookings are more prone to cancellation.
4. ADR shows seasonal variation across the year.

Business Impact:
- Improve cancellation policies for high-risk segments
- Introduce pricing incentives for high ADR bookings
- Optimize overbooking strategy based on cancellation trends
"""
