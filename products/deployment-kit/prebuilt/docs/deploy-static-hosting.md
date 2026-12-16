# Deploy the Skill Exchange to a static host

[Download, verify, and extract the Prebuilt ZIP](install.md).

## Upload to a hosting service

1. Open your site's file manager and go to the folder served at the site's main URL. For Google Cloud Storage, open the bucket configured for the website.
2. On your computer, open the extracted `public/` folder. Select all the files and subfolders inside it and upload them to that destination. Keep the subfolders intact. After the upload, `index.html` should be at the top level.
3. Set the site's index page to `index.html` in the hosting settings. [Google Cloud Storage website settings](https://docs.cloud.google.com/storage/docs/hosting-static-website)

## Deploy to an Apache or NGINX server

1. Copy the extracted `public/` folder to the server.
2. Open the configuration for your site. In Apache, set `DocumentRoot` to the full path of the copied folder and `DirectoryIndex` to `index.html`. In NGINX, set `root` to the full path of the copied folder and `index` to `index.html`. [Apache document root](https://httpd.apache.org/docs/current/mod/core.html#documentroot) · [NGINX static file configuration](https://nginx.org/en/docs/beginners_guide.html#static)
3. Save the configuration and reload the web server.

## Verify the deployment

Open the site's published URL and confirm the catalog loads with styling. Open a skill page, select **Download skill package**, and confirm the ZIP downloads.
