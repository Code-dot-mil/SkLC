# Deploy with GitLab Pages

[Verify and extract the Prebuilt ZIP](install.md) before you begin. The included `.gitlab-ci.yml` publishes the site in `public/` to [GitLab Pages](https://docs.gitlab.com/user/project/pages/).

## Prepare the GitLab project

1. Create or select an empty [GitLab project](https://docs.gitlab.com/user/project/#create-a-blank-project). Confirm that you can push to its default branch.
2. Open **Settings > CI/CD > Runners**. Choose an available Linux runner with a Docker or Kubernetes executor and copy one of its tags. The runner must be able to pull the job image, which defaults to `alpine:3.24.2`. [How GitLab matches runner tags](https://docs.gitlab.com/ci/runners/configure_runners/#how-the-runner-uses-tags)
3. Under **Settings > CI/CD > Variables**, use the copied tag as the value of `PAGES_RUNNER_TAG`. Use an inherited group variable with that value or have a project Maintainer set the project variable. [Set a project CI/CD variable](https://docs.gitlab.com/ci/variables/#for-a-project)

For an internal registry, set `PAGES_IMAGE` to the full image reference, such as your approved mirror of the supplied Alpine image. You can also set `PAGES_IMAGE_REGISTRY`, `PAGES_IMAGE_REPOSITORY`, and `PAGES_IMAGE_TAG` separately. Use project or group CI/CD variables for these settings. [GitLab job image configuration](https://docs.gitlab.com/ci/yaml/#image)

## Add the release to the project

Copy all files and folders from the extracted ZIP into the root of your GitLab project. Keep the directory structure intact, including the `public/` directory and the hidden `.gitlab-ci.yml` file at the project root. [Commit and push the files](https://docs.gitlab.com/topics/git/commit/) to the project's default branch.

## Verify the deployment

Open **Build > Pipelines** and select the pipeline for your push. When the pipeline passes, open **Deploy > Pages** to [find the published site](https://docs.gitlab.com/user/project/pages/getting_started/pages_from_scratch/#deploy-and-view-your-website). Check that the catalog loads with styling, then open a skill page and download its ZIP.
