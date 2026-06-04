import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Load data
df = pd.read_csv('recession_probability.csv', parse_dates=['date'])
df.set_index('date', inplace=True)

# Create figure
fig, ax1 = plt.subplots(figsize=(14, 7))

# Plot probability
ax1.plot(df.index, df['recession_probability'], color='darkred', lw=2, label='Recession Probability (%)')
ax1.set_ylabel('Probability (%)', color='darkred', fontsize=12)
ax1.tick_params(axis='y', labelcolor='darkred')
ax1.set_ylim(0, 100)

# Shade NBER recessions
in_recession = False
start_date = None
first_label = True
for date, row in df.iterrows():
    val = row['nber_recession']
    # Check if value is numeric and equals 1.0 (handling possible NaNs)
    if pd.notna(val) and val == 1.0 and not in_recession:
        in_recession = True
        start_date = date
    elif (pd.isna(val) or val == 0.0) and in_recession:
        in_recession = False
        label = 'NBER Recession' if first_label else ""
        first_label = False
        ax1.axvspan(start_date, date, color='gray', alpha=0.3, label=label)

# if it ends in recession
if in_recession:
    label = 'NBER Recession' if first_label else ""
    ax1.axvspan(start_date, df.index[-1], color='gray', alpha=0.3, label=label)

plt.title('US Recession Probability over Time', fontsize=16, pad=15)
ax1.grid(True, linestyle='--', alpha=0.6)
ax1.legend(loc='upper left')

# Formatter
ax1.xaxis.set_major_locator(mdates.YearLocator(2))
ax1.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
fig.autofmt_xdate()

plt.tight_layout()

# Save chart
output_path = 'recession_probability_chart.png'

plt.savefig(output_path, dpi=300)

print(f"Saved chart to {output_path}")
