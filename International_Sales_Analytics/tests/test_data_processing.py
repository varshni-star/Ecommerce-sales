from pathlib import Path
import tempfile
import unittest

import pandas as pd

from backend.data_cleaning import (
    classify_source_rows,
    normalize_transactions,
)
from backend.business_analysis import build_business_analysis_report
from backend.data_loading import load_source_data
from backend.data_preprocessing import preprocess_transactions
from backend.customer_analysis import analyze_customers
from backend.exploratory_analysis import build_eda_summary
from backend.product_analysis import analyze_products
from backend.reporting import (
    build_business_decision_report,
    build_sales_analysis_report,
)
from backend.sales_analysis import analyze_sales
from backend.visualization import generate_charts


class DataProcessingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = pd.DataFrame(
            [
                ["0", "6/5/2021", "21-Jun", "ALICE", "STYLE1", "SKU-L", "L", "2", "10", "20"],
                ["1", "6/5/2021", "21-Jun", "ALICE", "STYLE1", "SKU-L", "L", "2", "10", "20"],
                ["2", "6/6/2021", "21-Jun", "ALICE", "STYLE1", "SKU-M", "M", "bad", "10", "20"],
                ["3", "SKU", "", "", "", "", "", "", "", ""],
                ["4", "CUSTOMER", "DATE", "Months", "Style", "SKU", "PCS", "RATE", "GROSS AMT", "Stock"],
                ["5", "ALICE", "6/5/2021", "21-Jun", "STYLE2", "SKU-XL", "3", "10", "30", "5"],
                ["6", "bad-date", "21-Jun", "BOB", "STYLE3", "SKU-S", "S", "1", "2", "2"],
                ["7", "6/7/2021", "21-Jun", "BOB", "STYLE4", "", "M", "1", "2", "2"],
            ],
            columns=[
                "INDEX",
                "DATE",
                "MONTHS",
                "CUSTOMER",
                "STYLE",
                "SKU",
                "SIZE",
                "PCS",
                "RATE",
                "GROSS_AMT",
            ],
        )

    def test_loader_normalizes_column_names(self) -> None:
        content = (
            " index , DATE , Months , CUSTOMER , Style , SKU , Size , PCS , RATE , GROSS AMT \n"
            "0,6/5/2021,21-Jun,ALICE,STYLE1,SKU-L,L,1,10,10\n"
        )
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "sales.csv"
            path.write_text(content, encoding="utf-8")
            loaded = load_source_data(path)

        self.assertEqual(
            loaded.columns.tolist(),
            [
                "INDEX",
                "DATE",
                "MONTHS",
                "CUSTOMER",
                "STYLE",
                "SKU",
                "SIZE",
                "PCS",
                "RATE",
                "GROSS_AMT",
            ],
        )
        self.assertEqual(loaded.loc[0, "PCS"], "1")

    def test_classifies_layouts_and_preserves_invalid_rows(self) -> None:
        classified = classify_source_rows(self.raw)
        transactions, malformed = normalize_transactions(classified)

        self.assertEqual(len(transactions), 4)
        self.assertEqual(len(malformed), 2)
        self.assertEqual(
            classified["SOURCE_ROW_CLASS"].value_counts().to_dict(),
            {
                "transaction_candidate": 6,
                "summary_or_stock": 1,
                "repeated_header": 1,
            },
        )
        second_layout = transactions.loc[
            transactions["SOURCE_LAYOUT"].eq("sales_layout_with_stock")
        ].iloc[0]
        self.assertTrue(pd.isna(second_layout["SIZE"]))
        self.assertEqual(second_layout["PCS"], 3)
        self.assertEqual(second_layout["RATE"], 10)
        self.assertEqual(second_layout["GROSS_AMT"], 30)
        self.assertEqual(second_layout["STOCK"], 5)
        self.assertEqual(transactions["SKU"].isna().sum(), 1)

    def test_duplicate_and_gross_flags_are_non_destructive(self) -> None:
        classified = classify_source_rows(self.raw)
        transactions, _ = normalize_transactions(classified)
        processed = preprocess_transactions(transactions)

        duplicate_rows = processed.loc[
            processed["STYLE"].eq("STYLE1"),
            "DUPLICATE_CANDIDATE",
        ]
        self.assertTrue(duplicate_rows.all())
        self.assertEqual(len(duplicate_rows), 2)
        self.assertEqual(len(processed), 4)
        self.assertEqual(int(processed["MISSING_SKU"].sum()), 1)
        self.assertTrue(processed["GROSS_VARIANCE"].eq(0).all())

    def test_shipping_lines_are_retained_but_not_ranked_as_products(self) -> None:
        raw = self.raw.copy()
        raw.loc[len(raw)] = [
            "8",
            "6/8/2021",
            "21-Jun",
            "ALICE",
            "SHIPPING",
            "SHIPPING",
            "1",
            "1",
            "5000",
            "0",
        ]
        classified = classify_source_rows(raw)
        transactions, _ = normalize_transactions(classified)
        processed = preprocess_transactions(transactions)
        products = analyze_products(processed)
        sales = analyze_sales(processed)

        self.assertEqual(len(processed), 5)
        self.assertTrue(processed.loc[processed["STYLE"].eq("SHIPPING"), "IS_SERVICE_LINE"].all())
        self.assertNotIn("SHIPPING", products["style_sales"]["STYLE"].tolist())
        self.assertEqual(int(products["service_sales"]["SERVICE_LINES"].sum()), 1)
        self.assertEqual(sales["sales_totals"].loc[0, "GROSS_SALES"], 72)
        self.assertEqual(sales["sales_totals"].loc[0, "UNITS_SOLD"], 8)
        self.assertEqual(sales["sales_totals"].loc[0, "WEIGHTED_AVERAGE_RATE"], 9)

    def test_monthly_growth_does_not_invent_missing_periods(self) -> None:
        raw = self.raw.iloc[[0]].copy()
        raw.loc[1] = [
            "9",
            "8/5/2021",
            "21-Aug",
            "ALICE",
            "STYLE1",
            "SKU-L",
            "L",
            "1",
            "10",
            "10",
        ]
        classified = classify_source_rows(raw)
        transactions, _ = normalize_transactions(classified)
        processed = preprocess_transactions(transactions)
        monthly = analyze_sales(processed)["monthly_sales"]

        self.assertEqual(monthly["MONTH"].tolist(), ["2021-06", "2021-08"])
        self.assertTrue(pd.isna(monthly.iloc[1]["GROSS_SALES_GROWTH_PCT"]))
        self.assertTrue(pd.isna(monthly.iloc[1]["UNITS_GROWTH_PCT"]))

    def test_business_report_contains_actual_output_sections(self) -> None:
        classified = classify_source_rows(self.raw)
        transactions, _ = normalize_transactions(classified)
        processed = preprocess_transactions(transactions)
        report = build_business_analysis_report(
            processed,
            analyze_sales(processed),
            pd.DataFrame(
                {
                    "CUSTOMER": ["ALICE"],
                    "GROSS_SALES": [50],
                    "UNITS_SOLD": [8],
                    "TRANSACTION_ROWS": [4],
                    "SERVICE_LINES": [0],
                    "REVENUE_SHARE": [1.0],
                    "CUMULATIVE_REVENUE_SHARE": [1.0],
                }
            ),
            analyze_products(processed),
        )

        self.assertIn("### Monthly growth trends", report)
        self.assertIn("### Weighted average selling rate", report)
        self.assertIn("| ALICE | 50 | 8 |", report)

    def test_sales_and_decision_reports_use_current_aggregates(self) -> None:
        classified = classify_source_rows(self.raw)
        transactions, malformed = normalize_transactions(classified)
        processed = preprocess_transactions(transactions)
        quality = build_eda_summary(
            self.raw,
            classified,
            transactions,
            processed,
            malformed,
        )
        sales = analyze_sales(processed)
        customers = analyze_customers(processed)
        products = analyze_products(processed)
        chart_paths = [
            Path(name)
            for name in [
                "monthly_gross_sales.png",
                "monthly_quantity.png",
                "top_customers.png",
                "top_styles.png",
                "top_skus.png",
                "customer_contribution.png",
                "size_demand.png",
            ]
        ]

        report = build_sales_analysis_report(
            self.raw,
            processed,
            quality,
            sales,
            customers,
            products,
            chart_paths,
        )
        decision_brief = build_business_decision_report(
            sales,
            customers,
            products,
            quality,
        )

        self.assertIn(
            "![Monthly Gross Sales](../charts/monthly_gross_sales.png)",
            report,
        )
        self.assertIn("### Monthly Quantity Trend", report)
        self.assertIn("### Customer Contribution", report)
        self.assertNotIn("SKU Not recorded leads", report)
        self.assertIn("STYLE1", report)
        self.assertIn("What is the next three-month business strategy?", decision_brief)
        self.assertIn("Additional information / approval required", decision_brief)

    def test_static_chart_generator_writes_all_seven_views(self) -> None:
        classified = classify_source_rows(self.raw)
        transactions, _ = normalize_transactions(classified)
        processed = preprocess_transactions(transactions)
        sales = analyze_sales(processed)
        customers = analyze_customers(processed)
        products = analyze_products(processed)

        with tempfile.TemporaryDirectory() as temporary_directory:
            chart_paths = generate_charts(
                sales["monthly_sales"],
                customers,
                products["style_sales"],
                temporary_directory,
                products["sku_sales"],
                products["size_sales"],
            )

            self.assertEqual(len(chart_paths), 7)
            self.assertTrue(all(path.is_file() and path.stat().st_size > 0 for path in chart_paths))

    def test_actual_source_rows_reconcile_to_processed_sections(self) -> None:
        project_root = Path(__file__).resolve().parents[1]
        source_path = (
            project_root
            / "dataset"
            / "original"
            / "International sale Report.csv"
        )
        if not source_path.is_file():
            self.skipTest("Source dataset is intentionally not tracked in the public repository.")
        raw = load_source_data(source_path)
        classified = classify_source_rows(raw)
        transactions, malformed = normalize_transactions(classified)

        self.assertEqual(raw.shape, (37432, 10))
        self.assertEqual(len(transactions), 36391)
        self.assertEqual(len(malformed), 0)
        self.assertEqual(
            transactions["SOURCE_LAYOUT"].value_counts().to_dict(),
            {
                "original_sales_layout": 18635,
                "sales_layout_with_stock": 17756,
            },
        )
        self.assertEqual(int(transactions["SKU"].isna().sum()), 1434)
        self.assertEqual(int(transactions["SIZE"].isna().sum()), 17756)


if __name__ == "__main__":
    unittest.main()
