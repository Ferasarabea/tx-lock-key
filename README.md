# TX Lock & Key LLC

This repository contains a WordPress theme and its static design demo. The demo in docs allows indexing and includes tap-to-call links on every page. The verified Maps profile link appears only in the review section at the bottom of the homepage. Pages uses GitHub Actions. Push to main or manually run Publish TX Lock and Key after a custom domain change. The workflow publishes docs on ferasarabea.github.io and the indexable dist build on texaslockkey.com.

## WordPress setup

1. Make a backup of production. Test on a fresh staging installation with Post name permalinks and a single-site administrator who can publish unfiltered HTML.
2. Upload the zipped tx-lock-key folder under Appearance → Themes, activate it and open Appearance → TX site setup. The publish button creates 81 WordPress pages and sets the new front page. It skips occupied slugs. Check the results and reconcile any skipped pages before launch.
3. Edit each page in its Custom HTML block. Production phone links use +12105506890. Confirm the license, scheduling, and all service offerings, especially panic bars and mailbox work. Review the phone-only contact page before replacing an existing form.
4. Before migration, inventory every live URL. Retain existing pages outside this set. Preserve or permanently redirect changed paths such as /locksmith_service/car-key-replacement/ to /car-key-replacement/. Carry over analytics, forms and any SEO plugin settings. Use a WordPress-aware URL replacement for staging and theme asset links. Check canonicals, indexability and the WordPress or Yoast sitemap before submitting to Search Console.
5. The static demo is a snapshot. WordPress edits do not sync to GitHub. Run python3 build.py and python3 verify.py from the project root after editing markets.py, local_services.py, vehicle_guides.py, jobs.py, local.txt, guidance.txt, content.py, data, services, source templates or styling. Rebuilding replaces generated files, never database content.

## Keyword map

TX-Keywords.csv groups research terms by destination. Published seeds are drawn from public keyword research including https://digitalaxy.com/top-locksmith-ppc-keywords and https://skillmammoth.com/blog/locksmith-seo and common US lockout and fob terms. Suggested variations are editorial combinations, not measured search queries. No city volume or ranking is inferred. Validate demand by page and query in Search Console. Keep one useful page per intent and link between city and service pages.

## Search deployment

Publish one production copy. For WordPress use the WordPress or SEO plugin sitemap and canonical tags. To deploy as static HTML instead, run python3 build.py, python3 verify.py and python3 publish.py with the final HTTPS origin as its argument. Serve dist at that origin with directory index support. Verify HTTPS, real 404s, trailing slashes, robots.txt, sitemap.xml, canonicals and response headers before submitting the sitemap. Do not publish a build with a test origin.

Review excerpts and rating are a dated snapshot in content.py. Recheck the linked Google Maps listing before refreshing the snapshot. Confirm the correct published URL in the Business Profile. Track organic visits and calls from each city separately. Do not add unverified offices or aggregate rating markup. Existing WordPress pages need manual updates when the templates change.
