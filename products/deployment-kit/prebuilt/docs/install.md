# Install the prebuilt deployment kit

Download `deployment-kit-prebuilt-<version>.zip` from [SkLC Releases](https://github.com/Code-dot-mil/SkLC/releases). Before extracting it, follow [Verify the download](../README.md#verify-the-download) in the kit's root README. If you're reading this guide in the source repository, see the [Prebuilt README on GitHub](https://github.com/Code-dot-mil/SkLC/blob/main/products/deployment-kit/prebuilt/docs/README.md#verify-the-download).

## Extract the verified ZIP

After the checksum matches, extract the ZIP into a new directory. If you use `unzip`, run the following commands from the download directory and replace `<version>` with the version in the ZIP filename.

```sh
unzip "deployment-kit-prebuilt-<version>.zip" -d "deployment-kit-prebuilt-<version>"
cd "deployment-kit-prebuilt-<version>"
```

The ZIP contains `public/`, `docs/`, `README.md`, and `.gitlab-ci.yml` directly. ZIPs under `public/downloads/` are individual skill downloads served by the site.

## Deploy

For [GitLab Pages](deploy-gitlab-pages.md), copy the complete extracted package, including hidden files, into the target project. You also need Git configured with a commit name and email, permission to push to the project, and an available Linux runner that can pull the configured job image. The included job publishes `public/` directly.

For [another static host](deploy-static-hosting.md), serve the complete `public/` directory. Keep its directory structure unchanged so pages, assets, and skill downloads remain connected. Deployment requires no Python, Node.js, site build, or assessment tooling.
