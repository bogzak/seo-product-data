# Follow one offer from its entry to the selected variant

Use [evidence and acceptance](evidence.md). Decide whether the question is a missing group, an inaccessible variant link or a wrong offer. For a known broken URL you can report that fact without a feed. To confirm a mismatch, require the same offer and comparable conditions.

## Freeze the comparison

- Get the approved catalog record, seller, group key, SKU and option values. Keep identifiers as strings including leading zeros. Record any mapping between internal SKU and platform ID. A title, shared GTIN, minimum group price or group ID alone cannot identify the selected offer.
- Fix the market, currency, store or branch, buyer tier, quantity, unit, stock rule, tax treatment, promotion period, timezone, shipping scope and any login or location state. Compare an individual seller's offer to the same seller. Isolate list price, current public price, conditional discount, unit price, delivery cost and final basket total.
- Save source version and observation time for the catalog, feed creation, platform ingestion and item report, landing page, offer markup and basket. Check scheduled changes and caches first. When a historical comparison is impossible, request a synchronized sample or mark the difference unresolved. Never assume the current page describes a past report.
- Start from the expected inventory. Count offers, feed rows, exact landing URLs and affected templates separately. Isolate missing records in a complete channel, out-of-scope records, duplicates, unknown identifiers and many-to-many joins before comparing values. Keep conflicting rows for review. A partial export cannot prove absence.

## Test the route

1. Save the exact feed URL, listing link and each redirect. Preserve case, parameter order, repeated keys and the fragment for browser tests. Compare a clean direct entry, the path from the category, switching options, reload and a clean visit to the copied URL. Record whether each step preserves the expected selection.
2. Compare the selected SKU, image, price, currency and availability in the initial response, after startup without interaction, in the corresponding structured offer, and in an authorized test basket. Confirm visible choices and submitted item identity separately. An absent price is different from zero. When another variant opens, resolve its selection first. Avoid assigning the substitute's price or stock to the requested SKU.
3. For an unavailable combination check that the original state is explained and an alternative requires an explicit choice. Do not treat unavailable, preorder, delayed fulfillment, or a temporarily unknown quantity as interchangeable. Use a test environment or a supplied basket trace. Stop before checkout, payment, stock reservation or sending any real order.
4. Identify the first observed disagreement and trace its owner. A feed export, redirect rule, page component, markup generator and basket handler can have different update cycles. Check a sibling variant, an unavailable item and another market if relevant. Retest the original entries and preserve unaffected choices. Check later ingestion and actual display separately.

## Choose the target program

**Google.** [Variant markup](https://developers.google.com/search/docs/appearance/structured-data/product-variants) distinguishes a single product page with selectable variants and equally important pages for different variants. Keep a distinct directly addressable selection per variant. In the first design use one canonical for the group, usually the unselected base. In the second there is no one canonical for the whole group. Check each genuine page and its connections. A shared canonical does not authorize stripping the selection from a feed link. Check [paths or query parameters](https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites), group identity, differing options, the individual Product and Offer, and the actual selected image, price, availability and basket item. [AggregateOffer](https://developers.google.com/search/docs/appearance/structured-data/product-snippet) can summarize offers for the same product. Do not use it to describe a range of variants. For a purchasable page check [merchant listings](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing).

**Yandex.** Identify the specific surface. Compare the [product display](https://yandex.ru/support/webmaster/ru/search-appearance/product), [supported product markup](https://yandex.ru/support/webmaster/ru/supported-schemas/goods-prices) and submitted offer independently. The older [Goods and prices program](https://yandex.ru/support/webmaster/ru/goods-prices/shop-owners) is closed. Check the current feed and item reports when a feed participates. Preserve region and seller. A platform's selected offer cannot be inferred from markup alone.

For [Yandex product analytics](https://yandex.ru/support/webmaster/ru/service/offer-analytics) preserve the selected product, brand or category, period and comparison set. Impressions and clicks can include dynamic placements. A relative impression grade cannot give exact counts. A movement in visibility alone cannot establish that an offer passed or failed ingestion.

If a [dynamic placement](https://yandex.ru/support/direct/ru/general/dynamic-places) opens an unexpected variant, compare the configured campaign URL, selected destination, actual initial request and feed URL separately. A section ad may point straight to a product. Test the supplied feed link independently before assigning a feed or redirect defect.

## OpenLinx sample

Check [the crawl and scope](openlinx.md). The following query returns one row per internal URL plus its first observed redirect target when available, including variants without a page record. Join an independent feed from its own side, including other hosts. Follow later hops separately. If URL discovery normalized several input variants to one request, keep the original mapping for a direct retest. Use the private source before displaying any query string.

```sql
SELECT u.id, u.url, u.fetch_state, u.skip_reason, u.status_code,
       u.redirect_location, t.url AS next_url, u.body_truncated,
       p.title_1, p.canonical_url, p.structured_data_types, p.jsonld_parse_error_count
FROM urls AS u
LEFT JOIN urls AS t ON t.id = u.redirect_url_id
LEFT JOIN pages AS p ON p.url_id = u.id
WHERE u.is_internal = 1
ORDER BY u.id
```

An HTML product type or a 200 response cannot establish the selected SKU. Flag the route for inspection and obtain the missing fields before accepting it.
