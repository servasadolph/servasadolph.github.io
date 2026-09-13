---
title: "Projects"
permalink: /projects/
author_profile: true
---

Each project is designed with real-world deployment in mind — not just benchmark performance.

## Selected Projects

<div class="project-list">
  <article class="project-item">
    <h3>Domain Adaptation in Medical AI</h3>
    <p class="project-item__meta">2026 - Present</p>
    <p>A medical AI research project focused on building models that generalize across hospitals, imaging devices, and patient populations when clinical data distributions differ between source and target sites.</p>
    <p class="project-item__tags">Domain Adaptation, Transfer Learning, Medical Imaging, Clinical AI, Cross-site Generalization</p>
  </article>

  <article class="project-item">
    <h3>Medical Report Generator</h3>
    <p class="project-item__meta">2026 - Present</p>
    <p>An LLM-powered system that produces structured clinical reports and physician-style patient summaries from diagnostic data, enhanced with RAG for evidence grounding.</p>
    <p class="project-item__tags">LangGraph, RAG, FastAPI, LLMs, Python</p>
  </article>

  <article class="project-item">
    <h3>Project LITE — Salmonella Early Detection</h3>
    <p class="project-item__meta">2026.09 · Completed</p>
    <p><strong>What it is:</strong> a team project built during the <a href="/cv/#global-entrepreneurship-and-awards">FLOuRISH Academic Entrepreneurship Global Program 2026 in Japan</a> (Tokyo University of Agriculture and Technology), which went on to win the Interdisciplinary Innovation Award. LITE (Light-based Identification of Targeted Salmonella for Early Detection) is a rinsable sensor spray that farmers apply directly to tomato plants: DNA aptamers in the spray bind a Salmonella-specific surface protein, and that binding switches on a fluorescent signal visible under blue light where a contamination signal appears.</p>
    <p><strong>Why it matters:</strong> Salmonella on fresh produce is a growing, hard-to-see risk — a 2023-2025 outbreak linked to tomatoes affected hundreds of people across 17 European countries. Existing options force a trade-off: swab kits are fast but any positive still needs slow lab confirmation, and lab culture testing is reliable but too slow and costly for frequent, farm-wide checks. Neither supports the kind of continuous, localized monitoring that could catch contamination early and protect both consumers and farmers' livelihoods.</p>
    <p><strong>How it works:</strong> spray, recognition, fluorescence activation, automated detection, response and removal. The spray targets contamination directly on the plant surface, turning a slow, random-sample lab workflow into on-site "screen broadly, then confirm selectively" testing that can be repeated throughout the growing season with minimal equipment.</p>
    <p><strong>My part (AI):</strong> I designed the image-analysis workflow that makes the fluorescence signal faster and more consistent to read instead of relying only on human visual judgment. It takes a baseline photo of a plant before spraying and a second photo after, detects the plant/fruit regions, isolates fluorescence hotspots between the two images, computes a 0-100% signal score, and outputs a decision: PASS, HOLD (send to lab), or ISOLATE (remove).</p>
    <p class="project-item__tags">Biosensors, Fluorescence Imaging, Computer Vision, Food Safety, DNA Aptamers, FLOuRISH 2026</p>
  </article>

  <article class="project-item">
    <h3>Matokeo Yangu</h3>
    <p class="project-item__meta">2026 · Completed</p>
    <p>A bilingual platform that helps Tanzanian students check exam results and receive AI-guided advice on university and career pathways.</p>
    <figure class="project-item__media">
      <img src="/images/matokeo%20yangu.png" alt="System architecture and workflow diagram for Matokeo Yangu">
    </figure>
    <p class="project-item__tags">FastAPI, React PWA, Supabase/PostgreSQL, Hybrid search, RAG, Bilingual support</p>
  </article>

  <article class="project-item">
    <h3>WBC Detection & Classification</h3>
    <p class="project-item__meta">2021.09 - 2024 · Completed</p>
    <p>An automated pipeline for white blood cell detection, counting, and classification using YOLO and Vision Transformers. Optimized for deployment in resource-constrained clinical laboratories.</p>
    <figure class="project-item__media">
      <img src="/images/WBC%20Detection%20%26%20Classification.png" alt="Architecture diagram for the WBC detection and classification pipeline">
    </figure>
    <p class="project-item__tags">Python, YOLO, ViT, PyTorch, OpenCV</p>
  </article>

</div>
