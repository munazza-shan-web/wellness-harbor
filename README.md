# WellnessHarbor

WellnessHarbor is a static health and wellness publication with 40 original articles. Nutrition and Health & Wellness have 20 articles each. Each guide includes topic-specific references and related reading. The site uses plain HTML, CSS and JavaScript. There are no dependencies to build, no remote fonts, and no external scripts. The original harbor mark and generated editorial photography are included as local assets.

## Preview locally

Unzip the archive. Open `WellnessHarbor/index.html` in your browser. You can browse every page and use the article search without a server. For an HTTP test, enter the `WellnessHarbor` folder and run `python -m http.server 8000`, then open <http://localhost:8000/>. On Windows you can use `py` in place of `python`.

The delivered preview uses the reserved domain `https://example.com` in canonical URLs, the sitemap and the sitemap directive in robots.txt. It credits the publication by name. The client’s legal publisher, monitored email, and domain were not supplied.

## Configure the public edition

1. Run the command below from the extracted `WellnessHarbor` folder using Python 3. Replace the hostname, name, and email examples with your real details. Enter the exact public hostname you will use, including `www` when applicable.

   ```sh
   python tools/configure.py --domain "www.YOUR-DOMAIN.tld" --publisher "YOUR REAL PUBLISHER NAME" --email "editorial@YOUR-DOMAIN.tld"
   ```

   The command sets the publisher on About, Authors and Privacy, adds a clickable email link on Contact, and updates all canonical URLs, the sitemap, and robots.txt. Rerun it when these launch details change. Set up the mailbox separately with an email provider. Test delivery and replies from an outside account. The static site opens a visitor’s email app.

2. Review the articles and source links for your audience. Make any needed edits to the privacy policy and terms for the actual operator, host, email provider, retention practices, and audience locations. Have a qualified reviewer check health content where warranted and add a review credit only after that review occurs.
3. Keep the comment-only `ads.txt` until Google provides the actual authorized seller line. See [ADSENSE-CHECKLIST.md](ADSENSE-CHECKLIST.md).

## Upload to GitHub and preview with GitHub Pages

1. Create a repository. In GitHub, use **Add file → Upload files** or Git to upload the **contents** of `WellnessHarbor/` into the repository root, including all subfolders and `.nojekyll`. Ensure `index.html` is at the root. Uploading the ZIP itself will not publish the site.
2. Open **Settings → Pages → Build and deployment**. Select **Deploy from a branch**, then select your branch (typically `main`) and **/ (root)**. Save and open the address shown in Pages.
3. Check the [GitHub Pages hosting limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) before using it for the live ad-supported publication. GitHub Pages has restrictions on using the service to run an online business. Use it for staging if your intended production use does not fit those limits and deploy the same static files to a host that permits AdSense.

[GitHub Pages publishing instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Connect a custom domain

1. Verify ownership of the domain in your GitHub account or organization Pages settings using the TXT record GitHub supplies. In the repository’s **Settings → Pages → Custom domain**, save the hostname before pointing public DNS at GitHub.
2. At the DNS provider, set the `www` **CNAME** to `YOUR-USERNAME.github.io` (or `YOUR-ORG.github.io`), without a repository path. For an apex hostname, use the Pages **A** records listed in GitHub’s guide, or an **ALIAS/ANAME** to your account’s Pages hostname when supported. Follow the guide for routing both apex and www to your preferred hostname. Preserve email-related DNS records and avoid wildcard DNS for Pages.
3. Once DNS resolves and the certificate is available, turn on **Enforce HTTPS**. When GitHub writes a `CNAME` file to the publishing branch, keep it in future updates. If you use another production host, follow that host’s DNS and HTTPS instructions instead.
4. Run the launch configuration for the final hostname and upload the resulting changes. Confirm the final hostname and redirects, and visit `/robots.txt`, `/sitemap.xml`, and `/ads.txt` at the production domain root. Use a host and configuration that allow crawler access.

[GitHub guide to configuring a custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)

## What to edit

Article HTML is in `articles/`. The article index and the two category pages are static and should be updated together if titles or paths change. If you change filenames, check internal links and rerun the launch configuration to rebuild the sitemap. Page styles are in `assets/css/site.css`, and browser-side article search is in `assets/js/article-search.js`.
