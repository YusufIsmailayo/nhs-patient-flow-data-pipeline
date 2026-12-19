"""Keep only the specialty rows, and check they add up to the published total.

The source sheet has a "Total Activity" row (code "All") that already sums every
specialty. Summing it together with the specialty rows counts every attendance
twice, so every Gold output must drop it first.
"""

TOTAL_CODE = "All"


def specialty_rows(df, total_col="total"):
    is_total = df["main_specialty_code"] == TOTAL_CODE
    if is_total.sum() != 1:
        raise ValueError(f"Expected one 'Total Activity' row, found {int(is_total.sum())}")

    published = df.loc[is_total, total_col].iloc[0]
    rows = df.loc[~is_total].copy()
    summed = rows[total_col].sum()
    if summed != published:
        raise ValueError(
            f"Specialty rows sum to {summed:,.0f}, but the published total is {published:,.0f}"
        )
    return rows
