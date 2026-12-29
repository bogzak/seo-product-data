# Feed checks by destination

Retain a redacted copy of the exact item and feed status, not a mutable feed URL alone. Normalize one feed at a time. Keep escaped values and the original fragment locally to distinguish a broken export from a changed destination. Never upload test rows to a real account.

## Google Merchant Center

Use the current [landing page requirements](https://support.google.com/merchants/answer/4752265) and [item group guidance](https://support.google.com/merchants/answer/6324507) for the destination and target country. Check what is actually submitted and selected for desktop and mobile, including any tracking redirect. Preserve the correct variant through page initialization. Displayed price and availability must remain consistent with the offered terms.

- A [StoreBot request](https://support.google.com/merchants/answer/13294660) can reach a product, basket or checkout during verification. Match the timestamp, variant and returned content. [Verify the crawler class](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests) and check [Merchant Center exceptions](https://developers.google.com/crawling/docs/crawlers-fetchers/google-special-case-crawlers?hl=en) before interpreting robots.txt. A successful fetch alone leaves the item's acceptance, Googlebot access and customer demand unknown. Check the dated item report and ordinary search evidence separately.
- Check unique item IDs, appropriate grouping for real variants, equivalent variant attributes, the selected options and distinct landing URLs. Do not reuse the group identifier as a separate phantom product. Test two siblings with a different price and the same price. Wrong identity can be invisible in a price-only report.
- Compare public and member pricing separately. Check currency and dates of a sale at local boundaries. Identify supplemental overrides, updates and processing times, and recheck the effective offer if the sent data already matches the page. A current export alone cannot explain a platform decision.

## Yandex Products

Verify the intended [YML generation rules](https://yandex.ru/support/merchants/ru/connect/form-feed), encoding, unique offer identity, store, URL, region, relevant price, currency and availability. Compare the source generation start with later updates. A timestamp representing the end of a long build can make an older value appear newer than an intervening correction. Compare incoming values with the [item acceptance report](https://yandex.ru/support/merchants/ru/connect/about-feed), including rejected or partially accepted offers. File acceptance alone is insufficient.

For materially different local terms check [separate regional feeds](https://yandex.ru/support/merchants/ru/tips) and the target region of each offer. [Yandex Products and Market](https://yandex.ru/support/merchants/ru/features) can have different fields. Check each destination on its own. Do not guess missing availability from an unknown flag or assume that a store-wide price applies in every branch.

## When only a design is available

Specify source, option mapping, target URL, public price and stock, visible state, offer markup and basket identity for each of two variants and an unavailable choice. Name the latency allowance agreed with the owner and the evidence to collect within it. Keep acceptance of the template separate from ingestion and later visibility.
