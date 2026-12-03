---
layout: default
title: About
permalink: /
---

<section class="hero">
  <h1>{{ site.author.name }}</h1>
  <div class="hero-subtitle">{{ site.author.role }}</div>
  <div class="hero-affiliation">
    TIAD Laboratory, Faculty of Sciences and Techniques (FST), Sultan Moulay Slimane University, Béni Mellal, Morocco
  </div>
  <p>
    I am a PhD researcher in Artificial Intelligence at the TIAD Laboratory, Sultan Moulay Slimane University, supervised by Prof. Driss Ait Omar. My doctoral research focuses on <em>Intelligent Resource Optimization in UAV-Based Edge Networks</em>, bridging multi-agent reinforcement learning, safe control, and game-theoretic optimization.
  </p>
  <div class="pill-links">
    <a class="pill-link" href="mailto:{{ site.author.email }}">Email</a>
    <a class="pill-link" href="https://orcid.org/{{ site.author.orcid }}" target="_blank" rel="noopener">ORCID</a>
    <a class="pill-link" href="https://scholar.google.com/citations?user={{ site.author.scholar }}" target="_blank" rel="noopener">Google Scholar</a>
    <a class="pill-link" href="{{ '/assets/pdf/CV_Mahdi_Boughrous.pdf' | relative_url }}" target="_blank" rel="noopener">Download CV (PDF)</a>
  </div>
</section>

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
