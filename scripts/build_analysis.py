#!/usr/bin/env python3
"""Build static Q1-Q6 summaries from the college-town home sales CSV."""
import csv
import datetime as dt
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "college_town_home_sales.csv"
OUTPUT = ROOT / "data" / "analysis_summary.json"
MIN_PRICE = 10_000
MAX_PRICE = 5_000_000


def number(value):
    try:
        result = float(value)
    except (TypeError, ValueError):
        return None
    return result if math.isfinite(result) else None


def median(values):
    return statistics.median(values) if values else None


def main():
    with SOURCE.open(newline="", encoding="utf-8-sig") as source:
        sales = list(csv.DictReader(source))

    ids = [row["listing_id"] for row in sales]
    if len(ids) != len(set(ids)):
        raise ValueError("listing_id must be unique; rows are never deduplicated by address")

    all_city_prices = defaultdict(list)
    valid_city_prices = defaultdict(list)
    campus_prices_by_year = defaultdict(lambda: defaultdict(list))
    campus_days = defaultdict(list)
    campus_taxes = defaultdict(lambda: {"tax": 0.0, "price": 0.0, "rows": 0})
    campuses = set()

    for row in sales:
        city = f'{row["city"]}, {row["state"]}'
        campus = row["university"]
        campuses.add(campus)
        price = number(row["sale_price"])
        if price is None:
            continue
        all_city_prices[city].append(price)
        valid_price = MIN_PRICE <= price <= MAX_PRICE
        if valid_price:
            valid_city_prices[city].append(price)

            sale_date = row["sale_date"]
            if sale_date:
                year = dt.date.fromisoformat(sale_date).year
                if year in (2024, 2025):
                    campus_prices_by_year[campus][year].append(price)

            tax = number(row["tax_annual_amount"])
            if tax is not None and 0 < tax < 0.10 * price:
                aggregate = campus_taxes[campus]
                aggregate["tax"] += tax
                aggregate["price"] += price
                aggregate["rows"] += 1

            if row["list_date"] and row["contract_date"]:
                listed = dt.date.fromisoformat(row["list_date"])
                contracted = dt.date.fromisoformat(row["contract_date"])
                campus_days[campus].append((contracted - listed).days)

    q1 = [
        {"city": city, "count": len(prices), "median": median(prices)}
        for city, prices in valid_city_prices.items()
    ]
    q1.sort(key=lambda row: (-row["median"], row["city"]))

    q2 = []
    for city, prices in all_city_prices.items():
        mean = statistics.mean(prices)
        med = median(prices)
        q2.append({
            "city": city,
            "count": len(prices),
            "mean": mean,
            "median": med,
            "gapPct": (mean - med) / med * 100,
            "max": max(prices),
            "overMaxCount": sum(price > MAX_PRICE for price in prices),
        })
    q2.sort(key=lambda row: (-row["gapPct"], row["city"]))

    all_ranks = sorted(all_city_prices, key=lambda city: (-statistics.mean(all_city_prices[city]), city))
    valid_ranks = sorted(valid_city_prices, key=lambda city: (-statistics.mean(valid_city_prices[city]), city))
    q3 = [
        {
            "city": city,
            "allRank": all_ranks.index(city) + 1,
            "validRank": valid_ranks.index(city) + 1,
            "allMean": statistics.mean(all_city_prices[city]),
            "validMean": statistics.mean(valid_city_prices[city]),
        }
        for city in all_ranks
    ]

    q4 = []
    for campus in sorted(campuses):
        prices_2024 = campus_prices_by_year[campus][2024]
        prices_2025 = campus_prices_by_year[campus][2025]
        med_2024 = median(prices_2024)
        med_2025 = median(prices_2025)
        q4.append({
            "campus": campus,
            "count2024": len(prices_2024),
            "median2024": med_2024,
            "count2025": len(prices_2025),
            "median2025": med_2025,
            "changePct": (med_2025 - med_2024) / med_2024 * 100 if med_2024 else None,
        })
    q4.sort(key=lambda row: (-(row["changePct"] if row["changePct"] is not None else -math.inf), row["campus"]))

    q5 = [
        {"campus": campus, "count": len(campus_days[campus]), "medianDays": median(campus_days[campus])}
        for campus in campuses
    ]
    q5.sort(key=lambda row: (-row["medianDays"], row["campus"]))

    q6 = []
    for campus in campuses:
        total = campus_taxes[campus]
        q6.append({
            "campus": campus,
            "count": total["rows"],
            "taxSum": total["tax"],
            "priceSum": total["price"],
            "burdenPct": total["tax"] / total["price"] * 100 if total["price"] else None,
        })
    q6.sort(key=lambda row: (-(row["burdenPct"] if row["burdenPct"] is not None else -math.inf), row["campus"]))

    summary = {
        "datasetRows": len(sales),
        "validPriceRule": {"minimum": MIN_PRICE, "maximum": MAX_PRICE},
        "q1": q1,
        "q2": q2,
        "q3": q3,
        "q4": q4,
        "q5": q5,
        "q6": q6,
    }
    OUTPUT.write_text(json.dumps(summary, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT} from {len(sales):,} rows ({len(ids):,} unique listing IDs).")


if __name__ == "__main__":
    main()
