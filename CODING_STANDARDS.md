# Coding Standards

1. **Define the change.** Identify the behavior the caller needs and how to verify it. Keep unrelated cleanup separate so reviewers can trace the implementation and tests to the same requirement.

2. **Make the code easy to follow.** Give each function a clear responsibility. Use consistent names for the same concepts across code, tests, and documentation. Use comments to explain decisions whose rationale is easy to miss.

3. **Respect component ownership.** Keep implementation and tests with the component that owns the behavior. Reuse a supported API when it already meets the requirement. Share code when its callers depend on the same rules and should change together. Follow the [product boundaries](docs/product-boundaries.md) when a change spans components.

4. **Preserve public interfaces.** Preserve supported interfaces, including output and exit statuses on success and failure. If a change requires breaking compatibility, explain why the existing behavior cannot be preserved and document how affected callers should adapt.

5. **Validate inputs before changing state.** Check external data before using it to produce output. For example, verify that an assessment matches the current skill revision before including it in the catalog. When replacing a generated file, keep the last valid copy until its replacement is ready.

6. **Make failures actionable.** Report which operation failed and identify the affected input. When rejecting an assessment report, include the skill name and report path so the caller can locate it. Keep credentials out of logs and error messages.

7. **Test observable behavior.** Exercise the interface callers use and check both the expected result and relevant failure cases. For a bug fix, use a regression case that fails on the original implementation and passes with the fix.

8. **Verify the complete change.** Run the [local checks](CONTRIBUTING.md#local-checks) for the affected components. Review the final diff for unintended changes to behavior, dependencies, or generated files.
