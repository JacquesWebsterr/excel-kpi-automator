import pandas as pd


def process_operational_data(input_file: str, output_file: str) -> None:
    # Load raw operational log
    df = pd.read_csv(input_file)

    # 1. Clean column names and drop exact duplicates
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
    df = df.drop_duplicates()

    # 2. Fill missing numeric values and flag incomplete rows
    df["downtime_minutes"] = pd.to_numeric(df["downtime_minutes"], errors="coerce").fillna(0)
    df["units_produced"] = pd.to_numeric(df["units_produced"], errors="coerce").fillna(0)
    df["data_status"] = df.apply(
        lambda row: "CHECK_REQUIRED" if row["units_produced"] == 0 and row["downtime_minutes"] == 0 else "OK",
        axis=1,
    )

    # 3. Flag high-downtime anomalies (> 60 mins per shift)
    df["anomaly_flag"] = df["downtime_minutes"].apply(lambda x: "HIGH_DOWNTIME" if x > 60 else "NORMAL")

    # 4. Aggregate KPI summary by team/unit
    summary = (
        df.groupby("unit_name", as_index=False)
        .agg(
            total_shifts=("shift_date", "count"),
            total_units=("units_produced", "sum"),
            avg_units_per_shift=("units_produced", "mean"),
            total_downtime_hrs=("downtime_minutes", lambda x: round(x.sum() / 60, 2)),
            anomaly_count=("anomaly_flag", lambda x: (x == "HIGH_DOWNTIME").sum()),
        )
        .round(2)
    )

    # 5. Export cleaned data and executive summary to Excel
    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
        summary.to_excel(writer, sheet_name="KPI_Summary", index=False)
        df.to_excel(writer, sheet_name="Cleaned_Records", index=False)


if __name__ == "__main__":
    # Sample dataset generation for standalone testing
    sample_data = pd.DataFrame({
        "Shift Date": ["2026-12-01", "2026-12-01", "2026-12-02", "2026-12-02"],
        "Unit Name": ["Unit_A", "Unit_A", "Unit_A", "Unit_B"],
        "Units Produced": [145, 145, 98, 160],
        "Downtime Minutes": [15, 15, 85, 10],
    })
    sample_data.to_csv("raw_logs.csv", index=False)

    process_operational_data("raw_logs.csv", "weekly_kpi_report.xlsx")
    print("Report generated successfully: weekly_kpi_report.xlsx")
