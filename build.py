"""Build the static homepage and bibliography with Python's standard library."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAME = 'Sanjay Bhargav Dharavath'
URL = 'https://sanjay-810.github.io/'


def publication_html(paper):
    authors = ', '.join(f'<strong>{escape(n)}</strong>' if n == NAME else escape(n) for n in paper['authors'])
    links = ''.join(f'<a href="{escape(url, quote=True)}">{escape(label)} <span aria-hidden="true">↗</span></a>' for label, url in paper['links'].items())
    description = f'<p class="paper-description">{escape(paper["description"])}</p>' if paper.get('description') else ''
    award = f'<a class="award-badge" href="{escape(paper["award_url"], quote=True)}">{escape(paper["award"])}</a>' if paper.get('award') else ''
    return f'''<article class="paper" id="{escape(paper['id'], quote=True)}">
      <a class="paper-image" href="{escape(next(iter(paper['links'].values())), quote=True)}" aria-label="Read {escape(paper['title'], quote=True)}"><img src="{escape(paper['image'], quote=True)}" alt="{escape(paper['title'], quote=True)} — publication thumbnail" loading="lazy" width="640" height="360"></a>
      <div class="paper-content"><p class="venue">{escape(paper['venue'])} · {escape(paper['year'])}</p>
      <h3>{escape(paper['title'])}</h3>{award}<p class="authors">{authors}</p>{description}
      <div class="paper-links">{links}</div>
      <details class="citation"><summary>BibTeX</summary><button class="copy-citation" type="button" hidden>Copy BibTeX</button><span class="copy-status" role="status" aria-live="polite"></span><pre tabindex="0"><code>{escape(paper['bibtex'])}</code></pre></details></div>
    </article>'''


def news_html(news):
    def row(item):
        return f'<li><time datetime="{escape(item["date"])}">{escape(item["label"])}</time><a href="{escape(item["url"], quote=True)}">{escape(item["text"])}</a></li>'
    return '<ul class="news-list">' + ''.join(row(n) for n in news[:3]) + '</ul><details class="older-news"><summary>Earlier updates</summary><ul class="news-list">' + ''.join(row(n) for n in news[3:]) + '</ul></details>'


def structured_data(papers):
    person = {'@type': 'Person', '@id': URL+'#person', 'name': NAME, 'url': URL, 'jobTitle': 'PhD Researcher', 'email': 'mailto:sanjay.dharavath@unitn.it', 'affiliation': {'@type':'CollegeOrUniversity','name':'University of Trento','url':'https://www.unitn.it/en'}, 'knowsAbout':['3D computer vision','4D scene understanding','Neural rendering','Spatial intelligence'], 'sameAs':['https://github.com/sanjay-810','https://scholar.google.com/citations?user=WxXIJagAAAAJ','https://huggingface.co/sanjay810','https://www.linkedin.com/in/sanjay-dharavath-8332a3185/']}
    articles = [{'@type':'ScholarlyArticle','headline':p['title'],'datePublished':p['year'],'author':[{'@type':'Person','name':n} for n in p['authors']], 'url':p['links'].get('DOI', p['links'].get('Paper', next(iter(p['links'].values())))), 'isPartOf':{'@type':'PublicationIssue','name':p['venue']+' '+p['year']}} for p in papers]
    return '<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':[person]+articles},ensure_ascii=False).replace('<','\\u003c')+'</script>'


def build():
    papers = json.loads((ROOT / 'publications.json').read_text())
    news = json.loads((ROOT / 'news.json').read_text())
    template = (ROOT / 'template.html').read_text()
    peer = [p for p in papers if p['category']=='peer-reviewed']
    preprints = [p for p in papers if p['category']=='preprint']
    publications = '\n'.join(publication_html(p) for p in peer)
    if preprints:
        publications += '<h3 class="subsection">Preprints</h3>' + ''.join(publication_html(p) for p in preprints)
    output = template.replace('<!-- PUBLICATIONS -->', publications).replace('<!-- NEWS -->',news_html(news)).replace('<!-- STRUCTURED_DATA -->',structured_data(papers))
    (ROOT / 'index.html').write_text(output)
    (ROOT / 'publication_list.bib').write_text('\n\n'.join(p['bibtex'] for p in papers) + '\n')
    print(f'Built index.html and publication_list.bib with {len(papers)} publications and {len(news)} news items.')


if __name__ == '__main__':
    build()
