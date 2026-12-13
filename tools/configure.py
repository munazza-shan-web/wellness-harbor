"""Set launch details in the static files. Run again whenever they change."""

import argparse
from html import escape
from pathlib import Path
import re
from urllib.parse import quote
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = re.compile(r'(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}')
EMAIL = re.compile(r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@([A-Za-z0-9.-]+)")
EXAMPLE_DOMAINS = {'example.com', 'example.net', 'example.org'}


def is_public_hostname(host):
    return DOMAIN.fullmatch(host) and not any(
        host == reserved or host.endswith('.' + reserved)
        for reserved in EXAMPLE_DOMAINS
    )


def replace_block(html, block_name, contents):
    start = f'<!-- {block_name}:start -->'
    end = f'<!-- {block_name}:end -->'
    return re.sub(start + r'.*?' + end, lambda _: start + contents + end, html, flags=re.S)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--domain', required=True, help='Public hostname without https:// or path')
    parser.add_argument('--publisher', required=True, help='Real person or organization responsible for the site')
    parser.add_argument('--email', required=True, help='Monitored public contact address')
    args = parser.parse_args()
    try:
        domain = args.domain.strip().lower().encode('idna').decode('ascii')
    except UnicodeError:
        parser.error('Enter a valid hostname.')
    email = args.email.strip()
    publisher = args.publisher.strip()
    match = EMAIL.fullmatch(email)
    if not is_public_hostname(domain):
        parser.error('Enter the real public hostname without scheme, port, or path.')
    if not match or not is_public_hostname(match.group(1).lower()):
        parser.error('Enter a monitored email address with a valid public domain.')
    if not publisher or not publisher.isprintable():
        parser.error('Enter a publisher name on one line.')

    origin = f'https://{domain}'
    versions = []
    urls = []
    pages = sorted([*ROOT.glob('*.html'), *ROOT.glob('articles/*.html')])
    for file in pages:
        html = file.read_text(encoding='utf-8')
        path = file.relative_to(ROOT).as_posix()
        url = f'{origin}/' + ('' if path == 'index.html' else path)
        html, count = re.subn(
            r'(<link rel="canonical" href=")[^"]+(">)',
            lambda match: match[1] + url + match[2], html
        )
        if count != 1:
            raise SystemExit(f'Expected one canonical URL in {path}')
        html = replace_block(html, 'publisher', escape(publisher))
        email_link = f'<p><a href="mailto:{quote(email, safe="@.")}">{escape(email)}</a></p>'
        html = replace_block(html, 'contact', email_link)
        versions.append((file, html))
        urls.append(url)

    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n'
    sitemap += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap += ''.join(f'  <url><loc>{xml_escape(url)}</loc></url>\n' for url in urls)
    sitemap += '</urlset>\n'
    versions.append((ROOT / 'sitemap.xml', sitemap))
    versions.append((ROOT / 'robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {origin}/sitemap.xml\n'))
    for path, contents in versions:
        path.write_text(contents, encoding='utf-8')
    print(f'Configured {len(pages)} pages, sitemap.xml, and robots.txt for {origin}.')


if __name__ == '__main__':
    main()
