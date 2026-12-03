---
layout: default
description: "Mahdi Boughrous — PhD Researcher in Artificial Intelligence & Computer Science. Research on UAV-assisted Mobile Edge Computing, Multi-Agent Reinforcement Learning, Safe Control, and Mean-Field Games."
image: /assets/img/mahdi-boughrous.jpg
permalink: /
---

{% include hero.html %}

<h2>Research Interests</h2>
<div class="card-grid">
  <div class="card">
    <h3>UAV-Assisted Mobile Edge Computing</h3>
    <p>Intelligent resource allocation, 3D trajectory optimization, computation offloading, and aerial edge caching.</p>
  </div>
  <div class="card">
    <h3>Multi-Agent RL &amp; Safe Control</h3>
    <p>Bi-level MARL, permutation-equivariant architectures (Deep Sets), Control Barrier Functions (CBF), and curriculum learning.</p>
  </div>
  <div class="card">
    <h3>Optimization &amp; Game Theory</h3>
    <p>Mean-Field Games (MFG), Lyapunov drift-plus-penalty optimization, stochastic queue stability, and convex/KKT decomposition.</p>
  </div>
</div>
<p style="margin-top: 1rem;">
  <a href="{{ '/research/' | relative_url }}">Explore active research thrusts &rarr;</a>
  &nbsp;&middot;&nbsp;
  <a href="{{ '/cv/' | relative_url }}">View full Curriculum Vitae &rarr;</a>
</p>

<h2>Selected Articles</h2>
<ul class="pub-list">
  {% assign selected_articles = site.data.articles | where: "selected", true %}
  {% for pub in selected_articles %}
    {% include pub-item.html pub=pub %}
  {% endfor %}
</ul>
<p style="margin-top: 1rem;">
  <a href="{{ '/articles/' | relative_url }}">View all articles &rarr;</a>
</p>
