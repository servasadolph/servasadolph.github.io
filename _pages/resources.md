---
title: "Resources"
permalink: /resources/
author_profile: true
---

Guides, configuration files, scripts and templates I made and share openly. Free to use and fork.

## Local computer vs. Server

<div class="local-vs-server">
  <div class="local-vs-server__col">
    <h3>Your computer (Local)</h3>
    <p>Shown by a prompt like <code>C:\Users\...&gt;</code></p>
    <ul>
      <li>The PC or laptop in front of you</li>
      <li>VS Code, PuTTY, or another SSH client</li>
      <li>Install tools here, then connect out</li>
    </ul>
  </div>
  <div class="local-vs-server__arrow" aria-hidden="true">&harr;</div>
  <div class="local-vs-server__col">
    <h3>The server (Remote)</h3>
    <p>Shown by a prompt like <code>user@server:~$</code></p>
    <ul>
      <li>The remote Linux machine, often with a GPU</li>
      <li>Reached over SSH from your local computer</li>
      <li>Your code, data, and training jobs run here</li>
    </ul>
  </div>
</div>

<p class="local-vs-server__admin"><strong>Admin</strong> material is written for whoever manages the server itself &mdash; accounts, permissions, and disk space &mdash; rather than for someone only using it to run their own code.</p>

{% assign resources_visible = site.data.resources | where: "visible", true %}

{% assign cat_guide = resources_visible | where: "category", "guide" %}
{% if cat_guide.size > 0 %}
## Guides

<div class="resource-list">
  {% for resource in cat_guide %}{% include resource-card.html resource=resource %}{% endfor %}
</div>
{% endif %}

{% assign cat_config = resources_visible | where: "category", "config" %}
{% if cat_config.size > 0 %}
## Configuration files

<div class="resource-list">
  {% for resource in cat_config %}{% include resource-card.html resource=resource %}{% endfor %}
</div>
{% endif %}

{% assign cat_script = resources_visible | where: "category", "script" %}
{% if cat_script.size > 0 %}
## Scripts

<div class="resource-list">
  {% for resource in cat_script %}{% include resource-card.html resource=resource %}{% endfor %}
</div>
{% endif %}

{% assign cat_template = resources_visible | where: "category", "template" %}
{% if cat_template.size > 0 %}
## Templates

<div class="resource-list">
  {% for resource in cat_template %}{% include resource-card.html resource=resource %}{% endfor %}
</div>
{% endif %}

{% assign cat_slides = resources_visible | where: "category", "slides" %}
{% if cat_slides.size > 0 %}
## Slides

<div class="resource-list">
  {% for resource in cat_slides %}{% include resource-card.html resource=resource %}{% endfor %}
</div>
{% endif %}

{% assign supported_categories = "guide,config,script,template,slides,other" | split: "," %}
{% assign cat_other = resources_visible | where: "category", "other" %}
{% assign has_unknown_category = false %}
{% for resource in resources_visible %}
  {% unless supported_categories contains resource.category %}{% assign has_unknown_category = true %}{% endunless %}
{% endfor %}
{% if cat_other.size > 0 or has_unknown_category %}
## Other

<div class="resource-list">
  {% for resource in cat_other %}{% include resource-card.html resource=resource %}{% endfor %}
  {% for resource in resources_visible %}
    {% unless supported_categories contains resource.category %}{% include resource-card.html resource=resource %}{% endunless %}
  {% endfor %}
</div>
{% endif %}

Shared under CC BY 4.0 (text) and MIT (code) unless stated otherwise.
