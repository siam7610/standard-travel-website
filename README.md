# Standard Travel Agency & Visa Processing

Website for a travel, visa and language training agency in Chandpur, Bangladesh.

**Live:** https://standard-travel-bd.netlify.app

![Preview](docs/preview.png)

## Files

- `index.html` - the finished website in one file. Upload this to any host.
- `src/page.html` - the page to edit.
- `src/build.py` - puts the logo images into the page and writes `index.html`.
- `src/assets.py` - cuts the logo images from the original logo (needs Pillow).

## Making a change

Edit `src/page.html`, then run:

```bash
python3 src/build.py
```

Pushing to GitHub does not update the live site; upload the new `index.html` to the host.

The logo and business details belong to Standard Travel Agency & Visa Processing.
