import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import shutil

# 1. PATH SETUP (Absolute paths to avoid OneDrive confusion)
base_path = r"C:\Users\sidpa\OneDrive\Desktop\Unemployment Analysis with Python"
data_path = os.path.join(base_path, "data", "Unemployment_Rate_upto_11_2020.csv")
images_dir = os.path.join(base_path, "images")

# 2. FORCE CLEAN THE IMAGES DIRECTORY
if os.path.exists(images_dir):
    if os.path.isfile(images_dir): # If 'images' is a file, delete it
        os.remove(images_dir)
    else: # If it's a folder, clear it
        shutil.rmtree(images_dir)

os.makedirs(images_dir, exist_ok=True)

try:
    # 3. LOAD & PREPARE DATA
    df = pd.read_csv(data_path)
    df.columns = df.columns.str.strip()
    df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
    
    sns.set_theme(style="whitegrid")

    # --- PLOT 1: NATIONAL TREND (LINE) ---
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=df, x='Date', y='Estimated Unemployment Rate (%)', color='red', lw=2)
    plt.title('Unemployment Spike During COVID-19 (2020)', fontsize=15)
    plt.savefig(os.path.join(images_dir, "1_trend_line.png"))
    plt.close()

    # --- PLOT 2: REGIONAL IMPACT (BAR) ---
    plt.figure(figsize=(12, 8))
    region_avg = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean().sort_values()
    sns.barplot(x=region_avg.values, y=region_avg.index, palette='magma')
    plt.title('Average Unemployment Rate by State', fontsize=15)
    plt.savefig(os.path.join(images_dir, "2_regional_bar.png"))
    plt.close()

    # --- PLOT 3: AREA CHART (MONTHLY DISTRIBUTION) ---
    plt.figure(figsize=(12, 6))
    plt.stackplot(df['Date'].unique(), 
                  df.groupby('Date')['Estimated Unemployment Rate (%)'].mean(), 
                  color='skyblue', alpha=0.4)
    plt.title('Monthly Unemployment Volume', fontsize=15)
    plt.savefig(os.path.join(images_dir, "3_area_chart.png"))
    plt.close()

    # --- PLOT 4: HEATMAP (CORRELATION) ---
    plt.figure(figsize=(8, 6))
    numeric_df = df.select_dtypes(include=['float64', 'int64'])
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Feature Correlation Heatmap', fontsize=15)
    plt.savefig(os.path.join(images_dir, "4_heatmap.png"))
    plt.close()

    print("-" * 50)
    print(f"✅ DONE! 4 Visualizations saved in: {images_dir}")
    print("-" * 50)

except Exception as e:
    print(f"❌ FATAL ERROR: {e}")