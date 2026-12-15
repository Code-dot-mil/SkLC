# Product ownership and independence

This contract defines product ownership, allowed dependencies, and how to verify that customers can run each product independently. Follow it when changing product structure, dependencies, packaging, CI, or tests. See [Architecture](architecture.md) for the product overview and delivery flow.

## Ownership

Each product under `products/` owns its source code, documentation, configuration, tests, and fixtures. It also owns any scripts and CI workflows that customers use to install, run, or deploy it.

`maintainer/` contains packaging, release, and repository administration tools and their tests. Packaging tools used only by SkLC maintainers belong here, even if they produce just one product. Maintainer tools may call product code. Customer products must run independently of maintainer tools.

Each download must include the files required by its documented workflows and list any tools or services customers must supply. Tests and local development settings may stay in the source tree.

## Directory structure

```text
products/
  assessment-kit/
  skill-bundle/
  skill-bundle-assessments/
  deployment-kit/
    prebuilt/
    operator/
      src/
      tests/
      site/
      pyproject.toml
maintainer/
.github/workflows/
```

Keep each deployment kit’s files in its own directory. `deployment-kit/operator/` owns the `skill_exchange` catalog generator, the Astro site source, and the build tools. `deployment-kit/prebuilt/` owns its deployment guide and workflow. Maintainer tooling packages the site built from Operator’s source into the Prebuilt download.

## CI and composition

Maintainer CI checks the SkLC repository and builds its releases. Its GitHub Actions workflows live under `.github/workflows/`. The tools that assemble and release the downloads live under `maintainer/`.

Each kit owns the customer workflows it ships. Operator owns its assessment, build, and deployment workflows. Prebuilt owns its publish-only workflow. These workflows run in the customer’s GitLab or GitHub repository independently of SkLC maintainer CI. Installing the Skill Bundle or Assessment kit wheel does not require a CI pipeline.

A kit can ship files from another product. For example, the Operator ZIP includes the Assessment kit wheel and guide, plus copies of the bundled skill folders and their matching assessment reports. Each original product still owns those files in the SkLC repository. Maintainers can assemble candidate downloads from the files at the candidate revision before publishing the release.

Customer installations and CI use only the files shipped with the product and the dependencies listed in its guide. They must run independently of other product directories and maintainer tooling in the SkLC checkout.

## Tests and independence

Keep each product’s tests, fixtures, and test helpers with that product. Test it through its supported interfaces using its included files and installed dependencies. Keep tests that assemble several products or check release packaging in `maintainer/`. Run those tests against the assembled downloads and supported product interfaces.

Developers can share a development environment and assemble downloads in the SkLC checkout. Verify each packaged download outside that checkout using only the files it ships and the prerequisites listed in its guide.

- For Prebuilt, follow the kit’s guide to install and deploy the site.
- For Operator, follow the kit’s guide to install it and run its build and CI workflow in a customer repository.

## Placement examples

| Capability                                                | Owner          |
| --------------------------------------------------------- | -------------- |
| Operator ZIP packaging tools and their tests              | `maintainer/`  |
| Catalog generator used by customers and maintainer CI     | Operator kit   |
| GitLab job building a customer's Operator instance        | Operator kit   |
| Skill folders included in the Operator ZIP                | Skill Bundle   |
| Assessment validation tests and their fixtures            | Assessment kit |
| Integration tests that assemble several product downloads | `maintainer/`  |
