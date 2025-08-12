import pandas as pd

Product = pd.read_csv("./downloads/csv/product.csv")
print(Product)

Revenue=pd.read_csv("./downloads/csv/Revenue.csv")
print(Revenue)

Performance=pd.read_csv("./downloads/csv/Campaign Performance.csv")
print(Performance)

product_revenue = Product.groupby('Product Name')['Total Ordered Product Value'].sum().reset_index()
#A
top_10_products_overall = product_revenue.sort_values(by='Total Ordered Product Value', ascending=False).head(10)
print(top_10_products_overall)
#B
bottom_10_products_overall = product_revenue.sort_values(by='Total Ordered Product Value', ascending=True).head(10)
print(bottom_10_products_overall)
#C
Revenue['Day'] = pd.to_datetime(Revenue['Day'], format='%b %d %Y',)

Revenue['Month'] = Revenue['Day'].dt.to_period('M')

revenue_per_month = Revenue.groupby('Month')['Total Placed Order Value'].sum().reset_index()
print(revenue_per_month)
#D
Performance['Day'] = pd.to_datetime(Performance['Day'],format='%b %d %Y',)

end_date = Performance['Day'].max()

start_date = end_date - pd.DateOffset(months=12)

Performance_12m = Performance[(Performance['Day'] > start_date) & (Performance['Day'] <= end_date)].copy()

Performance_12m.fillna(0, inplace=True)

Performance_12m['Month'] = Performance_12m['Day'].dt.to_period('M')

Campaign_Performance = Performance_12m.groupby(['Month', 'Campaign Channel']).agg(
    Total_Placed_Order_Value=('Total Placed Order Value', 'sum'),
    Total_Placed_Order=('Total Placed Order', 'sum'),
    Total_Opens=('Total Opens', 'sum'),
    Total_Clicks=('Total Clicks', 'sum'),
    Total_Recipients=('Total Recipients', 'sum')
).reset_index()
print(Campaign_Performance)
#E
df_revenue_12m = Revenue[(Revenue['Day'] > start_date) & (Revenue['Day'] <= end_date)].copy()

aov_12m = df_revenue_12m.groupby('Month').agg(
    Total_Revenue=('Total Placed Order Value', 'sum'),
    Total_Orders=('Total Placed Order', 'sum')
).reset_index()
aov_12m['AOV'] = aov_12m['Total_Revenue'] / aov_12m['Total_Orders']
print(aov_12m)

output_filename = 'Data_Analysis_Results.xlsx'
with pd.ExcelWriter(output_filename, engine='openpyxl') as writer:
    top_10_products_overall.to_excel(writer, sheet_name='Top 10 Products', index=False)
bottom_10_products_overall.to_excel(writer, sheet_name='Bottom 10 Products', index=False)
revenue_per_month.to_excel(writer, sheet_name='Revenue Per Month', index=False)
Campaign_Performance.to_excel(writer, sheet_name='Campaign Performance', index=False)
aov_12m.to_excel(writer, sheet_name='AOV Last 12 Months', index=False)

print(f"Analysis complete. The results have been saved to a single Excel file named '{output_filename}' with separate sheets for each analysis.")


