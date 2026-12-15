# ahhyunyuh.github.io

Personal academic website of Ahhyun Yuh, built with Jekyll and served by GitHub Pages
(GitHub builds it automatically on every push to `main`).

- `index.html`: about, news
- `projects.html`: projects (Penn4C, iCareLoop, BlinkWise)
- `publications.html`: selected publications
- `blog.html`: blog index (lists everything in `_posts/`)
- `_posts/`: blog posts, one Markdown file each, named `YYYY-MM-DD-short-title.md`
- `_drafts/`: unpublished drafts (see `example-post.md` for the format)
- `_layouts/`: shared page and post templates (nav bar, footer)
- `assets/css/style.css`: styles
- `assets/pdf/Ahhyun_Yuh_CV.pdf`: CV linked from the nav bar
- `assets/img/profile.jpg`: profile photo

To add news, add a row at the top of the `<table class="news">` in `index.html`.

Preview locally: `jekyll serve --drafts`, then open http://localhost:4000.

## Substack

Set `substack_url` in `_config.yml` to your Substack address. Then:

- **Posts written on Substack** are pulled into the blog automatically every 6 hours by
  `.github/workflows/sync-substack.yml` (or right away via Actions > Sync Substack posts > Run workflow).
  They show a short excerpt and link to Substack for the full post.
- **Posts written here** can add `substack: <post URL>` to their header to show a
  "Read and comment on Substack" button.
- Every post page shows a "Subscribe on Substack" button.
