---
layout: page
permalink: /research/
title: research
description: >-
  I study how algorithmic systems shape people's everyday experiences and how their design decisions
  can produce or amplify harm. My work combines large-scale empirical audits, analysis of real-world
  user interactions, and community-informed research on online platforms and AI chatbots to inform
  safer, more accountable systems.
highlights: # phrases of the description shown as highlighted words
  - algorithmic systems
  - large-scale empirical audits
  - online platforms and AI chatbots
links: # phrases of the description that link to a key paper; `paper` shows on hover
  - phrase: design decisions
    url: https://doi.org/10.1145/3359301
    paper: "Ali et al. 2019, Discrimination through Optimization: How Facebook's Ad Delivery Can Lead to Biased Outcomes"
  - phrase: produce or amplify harm
    url: https://arxiv.org/abs/2210.05791
    paper: "Shelby et al. 2023, Sociotechnical Harms of Algorithmic Systems: Scoping a Taxonomy for Harm Reduction"
  - phrase: large-scale empirical audits
    url: https://websites.umich.edu/~csandvig/research/Auditing%20Algorithms%20--%20Sandvig%20--%20ICA%202014%20Data%20and%20Discrimination%20Preconference.pdf
    paper: "Sandvig et al. 2014, Auditing Algorithms: Research Methods for Detecting Discrimination on Internet Platforms"
  - phrase: real-world user interactions
    url: https://cdn.openai.com/pdf/a253471f-8260-40c6-a2cc-aa93fe9f142e/economic-research-chatgpt-usage-paper.pdf
    paper: "Chatterji et al. 2025, How People Use ChatGPT"
  - phrase: community-informed research
    url: https://arxiv.org/abs/2209.07572
    paper: "Birhane et al. 2022, Power to the People? Opportunities and Challenges for Participatory AI"
# both drawn by _sketches/page_sketches.py
title_drawing: research-icon.svg
illustration: research.svg
illustration_alt: A big phone with its screen taken off, showing the cogs inside. A woman points at a terracotta cog, and a man beside her takes notes.
years: [2022]
type: [ongoing, published]
# type: [published]
nav: true
display_categories: [themes]
nav_order: 1
---

<!-- _pages/publications.md -->
<div class="publications">
{%- for y in page.type %}
  <h2 class="year">{{y}}</h2>
  {% bibliography -f papers -q @*[metatype={{y}}]* %}
{% endfor %}

<p class="drawings-credit">Drawings after Reechik Banerjee's illustrations for Diagram Chasing's <a href="https://diagramchasing.fun/2024/votes-in-a-name">Votes in a Name</a>.</p>

</div>
