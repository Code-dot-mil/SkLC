# How to validate checksum on a downloaded file

Calculate its SHA-256 and compare it with the digest shown for that asset before installing. For example, on Linux:

```sh
sha256sum 'skill_assessment-<version>-py3-none-any.whl'
```

On macOS, use `shasum -a 256` instead; in PowerShell, use `Get-FileHash -Algorithm SHA256`. Compare the hexadecimal result with the release asset's digest, ignoring its `sha256:` prefix. The wheel version corresponds to the release version under Python packaging normalization.

On Windows: Expand that asset's details to see its `sha256:` digest. Replace `<version>` below with the downloaded version and calculate its SHA-256:

```sh
sha256sum skill-bundle-<version>.zip
```

On macOS: use `shasum -a 256` in place of `sha256sum`. Compare the 64-character result with GitHub's digest for that asset, ignoring the `sha256:` prefix. If they differ, stop and download it again. Once they match, unzip and proceed with installation.
