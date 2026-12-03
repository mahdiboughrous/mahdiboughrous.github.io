---
layout: default
title: Articles & Publications
description: "Academic publications and preprints by Mahdi Boughrous on UAV-CacheTrace V1.0, Mean-Field Games for Mobile Edge Computing, and Multi-Agent Reinforcement Learning."
permalink: /articles/
---

<h1>Articles</h1>
<p>
  For the latest citation record, see my <a href="https://orcid.org/{{ site.author.orcid }}" target="_blank" rel="noopener">ORCID</a> or <a href="https://scholar.google.com/citations?user={{ site.author.scholar }}" target="_blank" rel="noopener">Google Scholar</a> profile.
</p>

<ul class="pub-list">
  {% for pub in site.data.articles %}
    {% include pub-item.html pub=pub %}
  {% endfor %}
</ul>
