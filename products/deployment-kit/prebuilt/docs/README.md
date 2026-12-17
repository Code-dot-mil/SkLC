# SkLC Prebuilt Deployment Kit

This package contains a built Skill Exchange site that can be deployed without building the site or running assessment tools.

## Download the package

Download `deployment-kit-prebuilt-<version>.zip` from [SkLC releases](https://github.com/Code-dot-mil/SkLC/releases).

### Verify the download

Before opening or installing the file, compare its SHA-256 checksum with the digest GitHub shows next to that exact filename under **Assets** on the release page.

Open a terminal in the folder containing the download. Replace `<filename>` with the full name of the downloaded file, including its extension, and run the command for your system.

On Linux, run this command.

```sh
sha256sum -- "<filename>"
```

On macOS, run this command.

```sh
shasum -a 256 -- "<filename>"
```

In Windows PowerShell, run this command.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath "<filename>"
```

Compare the 64 hexadecimal characters in the output (the **Hash** column in PowerShell) with GitHub's digest. Ignore letter case and the `sha256:` prefix on GitHub. If the values match, continue. If they differ, download the same asset again and repeat the check. If they still differ, stop and report the mismatch to the project maintainers.

## Install and deploy

After the checksum matches, follow the [extraction instructions](docs/install.md). Then choose the guide for your host.

- [Deploy with GitLab Pages](docs/deploy-gitlab-pages.md)
- [Deploy to another web server or static host](docs/deploy-static-hosting.md)

The files under `public/` are the complete static site. Keep their directory structure unchanged so the pages, assets, and skill downloads remain connected.
