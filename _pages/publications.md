---
layout: page
permalink: /research/
title: research
description: List of published and ongoing research work
years: [2022]
type: [ongoing, published]
# type: [published]
nav: true
display_categories: [themes]
nav_order: 1
---

<!-- _pages/publications.md -->
<div class="publications">
  <!-- add research info - a bit about your intrests. -->

{%- for y in page.type %}
  <h2 class="year">{{y}}</h2>
  {% bibliography -f papers -q @*[metatype={{y}}]* %}
{% endfor %}

<p class="drawings-credit">Drawings after Reechik Banerjee's illustrations for Diagram Chasing's <a href="https://diagramchasing.fun/2024/votes-in-a-name">Votes in a Name</a>.</p>

</div>
