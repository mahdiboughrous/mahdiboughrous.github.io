---
layout: default
description: "Mahdi Boughrous — PhD Researcher in Artificial Intelligence & Computer Science. Research on UAV-assisted Mobile Edge Computing, Multi-Agent Reinforcement Learning, Safe Control, and Mean-Field Games."
image: /assets/img/mahdi-boughrous.jpg
permalink: /
---

<section class="hero">
  <div class="hero-content">
    <div class="hero-name-row">
      <h1>{{ site.author.name }}</h1>
      <div class="hero-icons">
        <a class="hero-icon-link" href="mailto:{{ site.author.email }}" aria-label="Email" title="Email">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <rect x="2" y="4" width="20" height="16" rx="2"/>
            <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>
          </svg>
        </a>
        <a class="hero-icon-link" href="https://orcid.org/{{ site.author.orcid }}" target="_blank" rel="noopener me" aria-label="ORCID" title="ORCID">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true">
            <path d="M12 0C5.372 0 0 5.372 0 12s5.372 12 12 12 12-5.372 12-12S18.628 0 12 0zM7.369 4.378c.525 0 .947.431.947.947s-.422.947-.947.947a.95.95 0 0 1-.947-.947c0-.525.422-.947.947-.947zm-.722 3.038h1.444v10.041H6.647V7.416zm3.562 0h3.9c3.712 0 5.344 2.653 5.344 5.025 0 2.578-2.016 5.025-5.325 5.025h-3.919V7.416zm1.444 1.303v7.444h2.297c3.272 0 4.022-2.484 4.022-3.722 0-2.016-1.284-3.722-4.097-3.722h-2.222z"/>
          </svg>
        </a>
      </div>
    </div>
    <div class="hero-subtitle">{{ site.author.role }}</div>
    <div class="hero-affiliation">
      TIAD Laboratory, Faculty of Sciences and Techniques (FST), Sultan Moulay Slimane University, Béni Mellal, Morocco
    </div>
    <p>
      I am a PhD researcher in Artificial Intelligence at the TIAD Laboratory, Sultan Moulay Slimane University, supervised by Prof. Driss Ait Omar. My doctoral research focuses on <em>Intelligent Resource Optimization in UAV-Based Edge Networks</em>, bridging multi-agent reinforcement learning, safe control, and game-theoretic optimization.
    </p>
    <div class="pill-links">
      <a class="pill-link" href="{{ '/assets/pdf/CV_Mahdi_Boughrous.pdf' | relative_url }}" target="_blank" rel="noopener">Download CV (PDF)</a>
    </div>
  </div>
  <div class="hero-photo-wrap">
    <img class="hero-photo" src="{{ '/assets/img/mahdi-boughrous.jpg' | relative_url }}" alt="Mahdi Boughrous — PhD Researcher in Artificial Intelligence and UAV Edge Networks" width="168" height="168" loading="eager">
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
