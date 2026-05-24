import pandas as pd
import matplotlib.pyplot as plt

# 1. CSV file ko load karo
df = pd.read_csv('sales_data.csv')

# 2. Total Sale ka naya column banao: Units * Price
df['Total_Sale'] = df['Units_Sold'] * df['Unit_Price']

# 3. Kaunsa product sabse zyada bika? 
product_sale = df.groupby('Product')['Total_Sale'].sum()
print("Product Wise Total Sale:")
print(product_sale)

# 4. Kaunse Region me sabse zyada sale hui?
region_sale = df.groupby('Region')['Total_Sale'].sum()
print("\nRegion Wise Total Sale:")
print(region_sale)

# 5. Excel me final report save karo - PEHLE
df.to_excel('Final_Report.xlsx', index=False)
print("\nFinal_Report.xlsx ban gaya! Check kar folder me.")

# 6. Graph banao - Product wise sale ka - BAAD ME
product_sale.plot(kind='bar', title='Product Wise Sales')
plt.xlabel('Product')
plt.ylabel('Total Sale in Rs')
plt.tight_layout()
plt.savefig('sales_graph.png')  # Graph bhi save ho jayega
plt.show()
print("Graph bhi save ho gaya: sales_graph.png")