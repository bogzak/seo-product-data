# SEO Product Data

Track a variant, price and availability from the submitted item through direct visits, structured offers and a test cart. Inspect a design, redacted feed sample or browser evidence. An optional offline comparison works on synchronized records.

For Google Shopping, [separate StoreBot checks from item acceptance](references/feeds.md#google-merchant-center). For a Yandex product, [verify the placement and exact destination](references/product-data.md#choose-the-target-program) before changing an offer link.

## Ask for a review

> Here are the approved SKU list and a redacted feed. The same price appears on the page but a different size ends up in the basket. Identify the first divergence and a control to preserve.

[Examples](examples/english.md) · [Audit guide](references/product-data.md) · [Browse all SEO skills for Google and Yandex](https://github.com/bogzak/seo-skills)

## Install

Review the [skill instructions](SKILL.md). From your project directory, run the [skills CLI](https://github.com/vercel-labs/skills) for the agents you use.

```sh
npx skills add bogzak/seo-product-data --project --agent codex --agent claude-code
npx skills list --project
```

Open a new session. Use `$seo-product-data` in Codex or `/seo-product-data` in Claude Code.

For a specific version, open the [releases](https://github.com/bogzak/seo-product-data/releases), download `seo-product-data.zip` and verify it against `SHA256SUMS`. Extract the ZIP into an empty folder. Place the entire `seo-product-data` folder in `.agents/skills/` for Codex or `.claude/skills/` for Claude Code.

For a manual update, save your edits outside the skills directory. Move the previous skill folder out of that directory before installing the new one. Extracting over an old copy can leave retired files in place.

If you extracted the folder next to your project, you can also install it from there.

```sh
npx skills add ../seo-product-data --project --agent codex --agent claude-code
```

For a manual review in chat, attach the Markdown edition and a redacted sample.

[Changes](CHANGELOG.md) · [MIT](LICENSE)
