---
title: "Publications"
permalink: /publications/
author_profile: true
---

[Google Scholar profile](https://scholar.google.com/citations?user=LCd83TUAAAAJ){: .profile-link}

{% assign journal_articles = site.data.publications | where: "type", "journal" %}
## Journal Articles

<div class="publication-list">
  {% for publication in journal_articles %}
  <article class="publication-item">
    <h3>{{ publication.title }}</h3>
    {% if publication.authors and publication.authors.size > 0 %}
      {% assign penultimate = publication.authors.size | minus: 1 %}
      <p class="publication-item__authors">{% for author in publication.authors %}{{ author }}{% if publication.authors.size == 2 and forloop.index == 1 %} and {% elsif forloop.last %}.{% elsif forloop.index == penultimate %}, and {% else %}, {% endif %}{% endfor %}</p>
    {% endif %}
    {% if publication.venue %}<p class="publication-item__venue">{{ publication.venue }}</p>{% elsif publication.year %}<p class="publication-item__venue">{{ publication.year }}</p>{% endif %}
    {% if publication.doi %}<p class="publication-item__links"><a href="https://doi.org/{{ publication.doi }}">DOI</a></p>{% endif %}
  </article>
  {% endfor %}
</div>

{% assign conference_papers = site.data.publications | where: "type", "conference" %}
## Conference Papers

<div class="publication-list">
  {% for publication in conference_papers %}
  <article class="publication-item">
    <h3>{{ publication.title }}</h3>
    {% if publication.authors and publication.authors.size > 0 %}
      {% assign penultimate = publication.authors.size | minus: 1 %}
      <p class="publication-item__authors">{% for author in publication.authors %}{{ author }}{% if publication.authors.size == 2 and forloop.index == 1 %} and {% elsif forloop.last %}.{% elsif forloop.index == penultimate %}, and {% else %}, {% endif %}{% endfor %}</p>
    {% endif %}
    {% if publication.venue %}<p class="publication-item__venue">{{ publication.venue }}</p>{% elsif publication.year %}<p class="publication-item__venue">{{ publication.year }}</p>{% endif %}
    {% if publication.note %}<p class="publication-item__note">{{ publication.note }}</p>{% endif %}
  </article>
  {% endfor %}
</div>

