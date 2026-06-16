import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

os.makedirs("data", exist_ok=True)

# ==================== SAMPLE REVENUE DATA ====================
def generate_revenue_data():
    dates = pd.date_range(start='2025-01-01', periods=12, freq='ME')
    data = {
        'Month': dates.strftime('%Y-%m'),
        'Revenue': np.random.randint(800000, 2500000, 12),
        'Marketing_Spend': np.random.randint(150000, 450000, 12),
        'New_Users': np.random.randint(8000, 25000, 12),
        'Transacting_Users': np.random.randint(1200, 6500, 12),
        'LTV': np.random.uniform(35, 85, 12).round(1),
        'CAC': np.random.uniform(22, 68, 12).round(1),
        'Take_Rate': np.random.uniform(0.18, 0.32, 12).round(3),
        'DAU': np.random.randint(4500, 18000, 12),
    }
    df = pd.DataFrame(data)
    df['LTV_CAC_Ratio'] = (df['LTV'] / df['CAC']).round(2)
    df.to_excel("data/sample_revenue_data.xlsx", index=False)
    print("✅ sample_revenue_data.xlsx created")

# ==================== SAMPLE INVESTOR DATA ====================
def generate_investor_data():
    months = pd.date_range(start='2025-01-01', periods=12, freq='ME').strftime('%Y-%m')
    data = {
        'Month': months,
        'Actual_Revenue': np.random.randint(900000, 2800000, 12),
        'AOP_Revenue': np.random.randint(950000, 2600000, 12),
        'Actual_EBITDA': np.random.randint(180000, 850000, 12),
        'AOP_EBITDA': np.random.randint(200000, 780000, 12),
        'Active_Users': np.random.randint(45000, 125000, 12),
        'Burn_Rate': np.random.randint(80000, 320000, 12),
        'Cash_Runway': np.random.randint(8, 22, 12),
    }
    df = pd.DataFrame(data)
    df['Revenue_Variance_%'] = ((df['Actual_Revenue'] - df['AOP_Revenue']) / df['AOP_Revenue'] * 100).round(1)
    df.to_excel("data/sample_investor_data.xlsx", index=False)
    print("✅ sample_investor_data.xlsx created")

# ==================== SAMPLE TELESALES DATA ====================
def generate_telesales_data():
    agents = [f"Agent_{i:02d}" for i in range(1, 16)]
    data = {
        'Agent_Name': np.random.choice(agents, 180),
        'Calls_Made': np.random.randint(35, 95, 180),
        'Connects': np.random.randint(12, 45, 180),
        'Meetings_Booked': np.random.randint(4, 18, 180),
        'Sales_Closed': np.random.randint(1, 9, 180),
        'Revenue_Generated': np.random.randint(45000, 285000, 180),
        'Avg_Call_Duration_min': np.random.uniform(4.5, 12.5, 180).round(1),
    }
    df = pd.DataFrame(data)
    df['Conversion_Rate'] = (df['Sales_Closed'] / df['Calls_Made'] * 100).round(2)
    df.to_excel("data/sample_telesales_data.xlsx", index=False)
    print("✅ sample_telesales_data.xlsx created")

if __name__ == "__main__":
    print("Generating sample data for testing...\n")
    generate_revenue_data()
    generate_investor_data()
    generate_telesales_data()
    print("\n🎉 All sample files created in /data folder!")