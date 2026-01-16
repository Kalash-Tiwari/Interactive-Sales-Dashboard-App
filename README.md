# Interactive Sales Dashboard App

An interactive data analytics application built with Python, Pandas, Plotly, and Streamlit to analyze sales performance and derive actionable insights from raw sales data.

## Features

- **File Upload**: Upload your own CSV sales dataset
- **Sample Data**: Pre-loaded sample sales dataset for instant exploration
- **Interactive Filters**: Filter data by date range, region, and product category
- **Key Performance Indicators (KPIs)**:
  - Total Revenue
  - Total Orders
  - Average Order Value
  - Total Profit (if cost data available)
- **Dynamic Visualizations**:
  - Monthly Revenue trend line chart
  - Top 10 Products by Revenue (table)
  - Revenue by Region (bar chart)
  - Revenue by Category/Product (treemap)
- **Data Exploration**: Full filtered dataset table view
- **Downloadable Reports**: Export summary and detailed data to Excel

## Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd "Interactive Sales Dashboard App"
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`.

## CSV Format

For custom data uploads, ensure your CSV includes these columns:
- `OrderDate` (YYYY-MM-DD format)
- `Region` (e.g., North, South, East, West)
- `Country` (e.g., USA, Canada)
- `ProductCategory` (e.g., Electronics, Furniture, Clothing)
- `Product` (product name)
- `Quantity` (numeric)
- `UnitPrice` (numeric)
- `Cost` (numeric, optional – required for profit calculations)

## Project Structure

```
.
├── app.py                # Main Streamlit application
├── utils.py              # Data processing and KPI computation utilities
├── requirements.txt      # Python dependencies
├── README.md             # This file
└── data/
    └── sample_sales.csv  # Sample dataset
```

## Key Functions

### `load_sample_data()`
Loads the pre-built sample sales CSV file.

### `process_data(df)`
Cleans and transforms raw data:
- Standardizes column names
- Parses dates
- Converts numeric fields
- Computes Revenue and Profit columns
- Fills missing categorical values

### `compute_kpis(df)`
Calculates key business metrics from filtered data.

## Usage

1. **Using Sample Data**: The app loads sample data by default for immediate exploration.
2. **Upload Custom Data**: Click "Upload CSV" in the sidebar and select your sales file.
3. **Apply Filters**: Use date range, region, and category filters to drill down into specific segments.
4. **Analyze**: Review KPIs, explore visualizations, and identify trends.
5. **Download Report**: Click "Download report (Excel)" to export your analysis.

## Technologies Used

- **Python 3.8+**
- **Streamlit**: Interactive web app framework
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive visualizations
- **openpyxl**: Excel file generation

## Future Enhancements

- Add more visualization options (scatter plots, heatmaps)
- Implement data validation and error handling
- Add predictive analytics (forecasting)
- Support for multi-file uploads
- Custom KPI definitions
- Email report distribution

## License

MIT License – feel free to use and modify this project.
