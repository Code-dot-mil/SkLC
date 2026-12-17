# Deployment site

Build and preview the Skill Exchange website from your Operator catalog.

## Preview the site locally

Generate the catalog data and downloads before starting the preview. The site reads them from `../.exchange/generated/`, relative to the site directory.

- **SkLC repository checkout.** Complete the [contributor setup](../../../../CONTRIBUTING.md#first-time-setup), then run `just generate` from the repository root.
- **Extracted Operator kit.** From the kit root, create `skills/` and `evidence/`, [choose the skills to serve](../docs/README.md#2-choose-the-skills-to-serve), and follow the [local setup](../docs/README.md#run-locally) through `python -m skill_exchange.cli generate`.

Change to `products/deployment-kit/operator/site/` in the checkout or `site/` in the extracted kit. Install the dependencies, copy the generated downloads into the site, and start the preview.

```sh
npm ci
npm run prebuild
npm run dev
```

Open the local URL printed in the terminal. Select a skill and confirm you can download its ZIP and both assessment reports. Run `npm run prebuild` again after regenerating the downloads. For a production build, run `npm run build` from the site directory. It runs `prebuild` automatically.

## Validate site changes

From the site directory, run `npm run lint` for TypeScript checks and `npm run typecheck:astro` for Astro checks.

**Repository checkout only.** Run `npm run lint:code` and `npm test` from the site directory. These commands use the checkout’s ESLint configuration and site tests. From the repository root, `just site-lint` runs all three static checks.

## Generated site data

In `../.exchange/generated/`, the catalog is in `index.json`, skill ZIPs are in `zips/`, and assessment reports are in `assessments/<skill>/`. The prebuild step copies the ZIPs and reports into the site's `public/downloads/` directory.

When you customize `site/`, your team maintains the site component and decides which upstream updates to apply.
