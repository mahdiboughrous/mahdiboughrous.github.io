---
layout: default
title: Publications
permalink: /publications/
---

<h1>Publications &amp; Manuscripts</h1>
<p>
  For the latest citation record, see my <a href="https://orcid.org/{{ site.author.orcid }}" target="_blank" rel="noopener">ORCID profile</a>.
</p>

<ul class="pub-list">
  {% for pub in site.data.publications %}
    {% include pub-item.html pub=pub %}
  {% endfor %}
</ul>
