"""Load and render the maintainer-authored editorial collection."""
import html
import re
from datetime import date
from validate_governance import parse


def load_posts(folder):
    posts = []
    for path in sorted(folder.glob('*.md')):
        if path.name == 'README.md':
            continue
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', path.stem):
            raise ValueError(f'{path}: filename must use lowercase letters, numbers and hyphens')
        data, body = parse(path.read_text(encoding='utf-8'))
        for key in ('title', 'author', 'date', 'description'):
            if not isinstance(data.get(key), str) or not data[key].strip():
                raise ValueError(f'{path}: {key} must be a non-empty string')
        try:
            date.fromisoformat(data['date'])
        except ValueError as exc:
            raise ValueError(f'{path}: date must be YYYY-MM-DD') from exc
        if not body.strip():
            raise ValueError(f'{path}: post body must not be empty')
        posts.append({**data, 'slug': path.stem, 'path': f'from-maintainers/{path.name}'})
    return sorted(posts, key=lambda post: (post['date'], post['slug']), reverse=True)


def post_index(posts):
    esc = html.escape
    rows = ''.join(f'<li><article class="proposal-row"><h3><a class="index-row-title" href="/governance/from-maintainers/{esc(p["slug"], quote=True)}/">{esc(p["title"])}</a></h3><div class="index-row-meta">{esc(p["author"])} · <time datetime="{esc(p["date"], quote=True)}">{esc(p["date"])}</time></div><p>{esc(p["description"])}</p></article></li>' for p in posts)
    collection = f'<ul class="index-list">{rows}</ul>' if rows else '<p class="index-empty">No posts have been published yet.</p>'
    return ('<main class="index-page"><div class="index-wrap"><nav class="index-breadcrumb" aria-label="Breadcrumb"><a href="/governance/">Governance</a><span aria-hidden="true">/</span><span>From Maintainers</span></nav><header class="index-header"><p class="index-eyebrow">OPEN DATA PRODUCTS GOVERNANCE</p><h1>From Maintainers</h1><p>Go under the hood with the specification maintainers: the questions, reasoning and design choices behind the standards.</p></header><section class="index-section"><div class="index-section-heading"><h2>Posts</h2><p>Maintainer perspectives on the work behind the specifications.</p></div>' + collection + '</section></div></main>')


def post_page(post, rendered):
    esc = html.escape
    return (f'<main class="proposal-page"><div class="proposal-wrap"><nav class="proposal-breadcrumb" aria-label="Breadcrumb"><a href="/governance/">Governance</a><span aria-hidden="true">/</span><a href="/governance/from-maintainers/">From Maintainers</a></nav><header class="proposal-header"><div class="proposal-labels"><span class="proposal-id">FROM MAINTAINERS</span></div><h1>{esc(post["title"])}</h1><dl class="proposal-metadata"><div><dt>Author</dt><dd>{esc(post["author"])}</dd></div><div><dt>Published</dt><dd><time datetime="{esc(post["date"], quote=True)}">{esc(post["date"])}</time></dd></div></dl></header><div class="proposal-layout maintainer-post-layout"><div class="proposal-content"><article class="proposal-article">{rendered}</article></div></div></div></main>')
