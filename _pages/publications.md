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
