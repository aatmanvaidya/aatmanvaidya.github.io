---
layout: page
permalink: /press/
title: press
description: Work mentions and media coverage
nav: true
nav_order: 2
---

<!-- _pages/press.md -->
<div class="press">
{% for item in site.data.press %}
  <div class="row press-item">
    <div class="col-auto press-icon">
      {% if item.icon %}<img src="{{ item.icon | prepend: '/assets/img/press/' | relative_url }}" alt="" loading="lazy">{% endif %}
    </div>
    <div class="col col-sm-3">
      <p class="press-year">{{ item.date }}</p>
      <p class="press-outlet">{{ item.outlet }}</p>
    </div>
    <div class="col-12 col-sm press-headline">
      <p><a href="{{ item.url }}" target="_blank" rel="noopener noreferrer">{{ item.title }}</a></p>
      {% if item.related %}
      <p class="press-related">Related work: {{ item.related }}</p>
      {% endif %}
    </div>
  </div>
  {% unless forloop.last %}<hr>{% endunless %}
{% endfor %}
</div>
