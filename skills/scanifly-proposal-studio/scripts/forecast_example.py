"""Build a synthetic 30-year solar cash and loan comparison and chart specs."""

import argparse
import csv
import json
import math
from pathlib import Path


HORIZON = 30
SYSTEM_COST = 16_500
DOWN_PAYMENT = 1_500
ANNUAL_USAGE_KWH = 9_000
FIRST_YEAR_PRODUCTION_KWH = 7_000
PRODUCTION_DEGRADATION = 0.005
MONTHLY_SERVICE_FEE = 12


def monthly_loan(principal, annual_interest, repayment_years, promo_months):
    """Yield the payment and closing balance for each month in the horizon."""
    rate = annual_interest / 12
    repayment_months = repayment_years * 12
    payoff_month = promo_months + repayment_months
    repayment_balance = principal * (1 + rate) ** promo_months
    if rate == 0:
        regular_payment = repayment_balance / repayment_months
    else:
        discount = -math.expm1(-repayment_months * math.log1p(rate))
        regular_payment = repayment_balance * rate / discount

    balance = principal
    for month in range(1, HORIZON * 12 + 1):
        amount_due = balance * (1 + rate)
        if month <= promo_months:
            payment = 0.0
        elif month < payoff_month:
            payment = min(regular_payment, amount_due)
        else:
            payment = amount_due
        balance = amount_due - payment
        yield payment, balance


def build_forecast(rate, inflation, loan_interest, loan_years, promo_months):
    payments = list(monthly_loan(SYSTEM_COST - DOWN_PAYMENT, loan_interest, loan_years, promo_months))
    cumulative_cash = -SYSTEM_COST
    cumulative_loan = -DOWN_PAYMENT
    rows = [{
        "year": 0,
        "utility_rate": None,
        "production_kwh": None,
        "bill_without_solar": None,
        "bill_with_solar": None,
        "utility_savings": None,
        "loan_payments": 0,
        "loan_balance": SYSTEM_COST - DOWN_PAYMENT,
        "annual_cash_flow": cumulative_cash,
        "annual_loan_flow": cumulative_loan,
        "cumulative_cash_flow": cumulative_cash,
        "cumulative_loan_flow": cumulative_loan,
    }]
    for year in range(1, HORIZON + 1):
        utility_rate = rate * (1 + inflation) ** (year - 1)
        production = FIRST_YEAR_PRODUCTION_KWH * (1 - PRODUCTION_DEGRADATION) ** (year - 1)
        service_fees = 12 * MONTHLY_SERVICE_FEE
        bill_without_solar = ANNUAL_USAGE_KWH * utility_rate + service_fees
        bill_with_solar = max(0, ANNUAL_USAGE_KWH - production) * utility_rate + service_fees
        savings = bill_without_solar - bill_with_solar
        year_end = year * 12
        loan_payments = sum(payment for payment, _ in payments[year_end - 12:year_end])
        annual_loan = savings - loan_payments
        cumulative_cash += savings
        cumulative_loan += annual_loan
        rows.append({
            "year": year,
            "utility_rate": utility_rate,
            "production_kwh": production,
            "bill_without_solar": bill_without_solar,
            "bill_with_solar": bill_with_solar,
            "utility_savings": savings,
            "loan_payments": loan_payments,
            "loan_balance": payments[year_end - 1][1],
            "annual_cash_flow": savings,
            "annual_loan_flow": annual_loan,
            "cumulative_cash_flow": cumulative_cash,
            "cumulative_loan_flow": cumulative_loan,
        })
    return rows


def currency(value, digits=0):
    sign = "-" if value < 0 else ""
    return f"{sign}${abs(value):,.{digits}f}"


def chart_spec(rows, period, loan_name):
    keys = (f"{period}_cash_flow", f"{period}_loan_flow")
    values = [row[key] for row in rows for key in keys]
    minimum, maximum = min(0, *values), max(0, *values)
    rough_step = max(1, (maximum - minimum) / 4)
    order = 10 ** math.floor(math.log10(rough_step))
    step = next(order * factor for factor in (1, 2, 5, 10) if order * factor >= rough_step)
    first_tick = math.floor(minimum / step)
    last_tick = max(first_tick + 1, math.ceil(maximum / step))
    axis_minimum = first_tick * step
    span = (last_tick - first_tick) * step

    def position(value):
        return 100 * (value - axis_minimum) / span

    groups = []
    for row in rows:
        year = row["year"]
        bars = []
        for key in keys:
            value = row[key]
            bars.append({
                "value": currency(value, 2),
                "height": 100 * abs(value) / span,
                "bottom": position(min(value, 0)),
            })
        groups.append({"name": f"Year {year}", "label": str(year) if year % 5 == 0 else "", "bars": bars})

    return {
        "title": f"{period.capitalize()} cash flow by year",
        "unit": "USD",
        "zero": position(0),
        "ticks": [
            {"at": position(tick * step), "label": currency(tick * step)}
            for tick in range(first_tick, last_tick + 1)
        ],
        "series": [
            {"label": "Cash", "color": "#168b80"},
            {"label": loan_name, "color": "#4865a0"},
        ],
        "groups": groups,
    }


def sustained_payback(rows, key):
    last_negative = max((row["year"] for row in rows if row[key] < 0), default=-1)
    return f"year {last_negative + 1}" if last_negative < HORIZON else "beyond modeled horizon"


def write_forecast(rows, output_dir, loan_name):
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "forecast.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        for row in rows:
            writer.writerow({
                key: round(value, 8 if key == "utility_rate" else 2) if isinstance(value, float) else value
                for key, value in row.items()
            })
    for period, filename in (("cumulative", "cash-flow-chart.json"), ("annual", "annual-cash-flow-chart.json")):
        spec = chart_spec(rows, period, loan_name)
        (output_dir / filename).write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rate", type=float, default=0.27, help="Year 1 flat utility rate in USD/kWh")
    parser.add_argument("--inflation", type=float, default=3, help="Annual utility rate increase in percent")
    parser.add_argument("--loan-rate", type=float, default=6.5, help="Annual loan interest in percent")
    parser.add_argument("--loan-years", type=int, default=20, help="Repayment years excluding the promo period")
    parser.add_argument("--promo-months", type=int, default=0, help="Months of deferred payment with interest")
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    if not math.isfinite(args.rate) or args.rate < 0:
        parser.error("The utility rate must be finite and nonnegative")
    if not math.isfinite(args.inflation) or args.inflation <= -100:
        parser.error("The annual rate increase must be finite and greater than -100 percent")
    if not math.isfinite(args.loan_rate) or args.loan_rate < 0:
        parser.error("The loan rate must be finite and nonnegative")
    if args.loan_years < 1 or args.promo_months < 0:
        parser.error("Use at least one repayment year and a nonnegative number of promo months")

    try:
        rows = build_forecast(args.rate, args.inflation / 100, args.loan_rate / 100, args.loan_years, args.promo_months)
        loan_name = f"{args.loan_years}-year loan at {args.loan_rate:g}%"
        if args.promo_months:
            loan_name += f" + {args.promo_months} deferred months"
        write_forecast(rows, args.output_dir, loan_name)
    except (OSError, ValueError, OverflowError) as error:
        parser.exit(2, f"Unable to generate forecast: {error}\n")
    print(f"Cash payback {sustained_payback(rows, 'cumulative_cash_flow')}")
    print(f"Loan payback {sustained_payback(rows, 'cumulative_loan_flow')}")
    print(f"Year {HORIZON} closing loan balance {currency(rows[-1]['loan_balance'], 2)}")


if __name__ == "__main__":
    main()
