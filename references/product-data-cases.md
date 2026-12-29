# Worked offer checks

## The price in markup and the item in the cart

A blue coat in M has one approved public price of EUR 119. The feed and visible offer agree. An older amount is in the nested Offer. The test basket adds size S. A single status for the page would conceal two separate errors. Check the structured price binding and the submitted variant key independently. Do not call the price for size S a discount on M.

```json
{
  "stages": ["feed", "page", "markup", "cart"],
  "cases": [{
    "case": "blue-m-public",
    "expected": {"sku":"B-M", "amount":"119.00", "currency":"EUR", "stock":"in_stock"},
    "observed": {
      "feed": {"sku":"B-M", "amount":"119", "currency":"EUR", "stock":"in_stock"},
      "page": {"sku":"B-M", "amount":"119", "currency":"EUR", "stock":"in_stock"},
      "markup": {"sku":"B-M", "amount":"99", "currency":"EUR", "stock":"in_stock"},
      "cart": {"sku":"B-S", "amount":"109", "currency":"EUR", "stock":"in_stock"}
    }
  }]
}
```

The result has one discrepant case across four observations. Two match, one amount differs and one selection is wrong. Fix the two sources. Repeat with M, an unaffected S and an unavailable L. Also test a direct URL with no selection to ensure the default is not being substituted for M.

## Optional local comparison

From the complete package run `python3 -I scripts/compare_offers.py examples/offers.json` with Python 3.10 or later. In a source folder without the examples, save the JSON above locally and pass its path. No network calls. Add `--details` only for a private report containing case keys and values. With a reading copy, use the same comparisons manually.

- Compare a single synchronized snapshot per input. Normalize each SKU through a verified mapping first. Use a distinct case key for each intended entry and context. Keep the mapping to the private URL, market, buyer and timestamp outside the file. Deduplicate confirmed copies only. Never resolve competing prices by choosing the lowest.
- Pick the relevant stages from `feed`, `listing`, `response`, `page` (selected after startup), `markup` and `cart`. A value must describe the same item, currency basis, unit, tax treatment and stock policy. The script compares four fields. Check images, URLs, time, quantity and conditions separately. It does not validate an entire feed.
- Supply all four expected fields as nonempty strings. Use the exact SKU, a nonnegative decimal amount with a dot when needed, a three-letter uppercase currency and a stock code of `in_stock`, `out_of_stock`, `preorder` or `backorder`. Confirm whether a zero is intended. Use partial objects for observed fields when only some are known. With no trusted expected offer, report disagreements without using the script to choose a winner.
- Omit an observation or use null when untested, inaccessible or not comparable. Use `"missing"` only for a required offer confirmed absent from a complete source. Use `"not_applicable"` only for a stage intentionally outside that case, such as a cart for an unavailable item. Test disabled purchasing separately.
- Unknown identity yields `unidentified`. A wrong SKU ends value comparison. Compare amounts numerically only in the same known currency. The script counts observed differences even in partial rows, so check omitted fields separately. An incomplete row without a known difference cannot pass. A case with any confirmed discrepancy is flagged even if another stage remains unknown. Passing requires at least one applicable observation and all applicable observations matched.

## Two regions

The price in region A differs from B and both agree with their approved terms. Inspect the target region of the individual feed and landing experience. Preserve the allowed differences. Retest a direct entry with no stored location and each selected region. A stale report and a newly updated feed require a dated comparison before blaming the generator.
