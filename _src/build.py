#!/usr/bin/env python3
"""Builds re-link.uz: one folder per company from companies.json.

re-link.uz/<slug> opens Play Market on Android, App Store on iPhone/iPad,
and shows both buttons on other devices.
Run: python3 _src/build.py  (from the site root)
"""
import html
import json
import os
import shutil

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)

PAGE = """<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} — ilovani yuklab olish</title>
<meta name="robots" content="noindex">
<link rel="icon" href="logo.svg" type="image/svg+xml">
<script>
(function () {{
  var ua = navigator.userAgent || '';
  var ios = /iPhone|iPad|iPod/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  var android = /Android/i.test(ua);
  var store = ios ? {ios_js} : android ? {android_js} : null;
  if (store) location.replace(store);
}})();
</script>
<link rel="stylesheet" href="../site.css">
</head>
<body>
<main>
  <img class="logo" src="logo.svg" alt="{name}" width="96" height="96">
  <h1>{name}</h1>
  <p class="place">{place}</p>
  <a class="btn" href="{android}">Google Play</a>
{ios_button}</main>
</body>
</html>
"""


def main():
    with open(os.path.join(SRC, 'companies.json'), encoding='utf-8') as f:
        companies = json.load(f)
    for c in companies:
        ios = c.get('ios')  # no iPhone app: iPhone gets the page with Google Play only
        out = os.path.join(ROOT, c['slug'])
        os.makedirs(out, exist_ok=True)
        shutil.copyfile(os.path.join(SRC, c['logo']), os.path.join(out, 'logo.svg'))
        page = PAGE.format(
            name=html.escape(c['name']),
            place=html.escape(c['place']),
            android=html.escape(c['android']),
            ios_button='  <a class="btn" href="%s">App Store</a>\n' % html.escape(ios) if ios else '',
            android_js=json.dumps(c['android']),
            ios_js=json.dumps(ios),
        )
        with open(os.path.join(out, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(page)
        print('built', c['slug'])


if __name__ == '__main__':
    main()
