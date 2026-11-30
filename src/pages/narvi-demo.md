---
type: page
order: 44
slug: narvi-demo
title: Narvi Demo
kicker: Demo
headline: Inventory answers before anyone promises.
description: A promotion and a purchase ahead, answered by the engine on a simulated world before anyone commits. Switch on the supplier’s delay and see what changes.
subject: Question on the demo
cta: Ask for a walk-through
published: 2026-11-23
updated: 2026-11-30
---

Marketing wants a promotion. A buyer wants to buy ahead. Both make sense on their own desk, and inventory hears about them last, when the promise is already out.

Here inventory answers first. The engine reads what is on the shelf, what is already promised and what is on its way, and answers each request before anyone commits. Then it does what a spreadsheet skips: it assumes each supplier will run late the way it already has, and answers again.

Switch on the supplier's delay below and see which answer changes, and which one holds.

<section class="demo" id="demo" aria-label="Two requests from other desks, answered by the engine">
<input class="demo-pick" type="checkbox" id="demo-delay">
<div class="demo-head">
<p class="demo-world">A simulated world, not any company’s operation.</p>
<p class="demo-hint"><span class="demo-off">The switch assumes each supplier runs late the way it already has. The engine then answers again.</span><span class="demo-on">Delay on: what is on its way arrives late, and the engine has answered again. Compare it with the answer before.</span></p>
<label class="demo-switch" for="demo-delay"><span class="demo-off">Switch on the supplier’s delay</span><span class="demo-on">Switch off the supplier’s delay</span></label>
</div>
<div class="demo-scenes">
<div class="demo-scene">
<h2>Marketing asks for a promotion</h2>
<p class="demo-item">SKU 1011, from Supplier 2</p>
<p class="demo-ask">Sales up 60% for 2 weeks, starting in 2 weeks: 19.8 units on top.</p>
<p class="demo-verdict"><span class="demo-off"><span class="demo-mark demo-fits">It fits</span> What is on the shelf and what arrives before the start cover it.</span><span class="demo-on"><span class="demo-mark demo-short">It does not fit</span> Nothing is left free for the promotion on that date.</span></p>
<ul class="demo-facts">
<li>Normal sales are held first, until the promotion ends: 66 units.</li>
<li>There are 47.4 units on the shelf, and <span class="demo-off">100.5 arrive before the start, on the promised date.</span><span class="demo-on">none arrive before the start, counting the delay.</span></li>
<li><span class="demo-off">Nothing is short.</span><span class="demo-on">19.8 units are short. A new order takes 42 days: it does not arrive for the start.</span></li>
</ul>
<h3>Paths the engine answered</h3>
<ul class="demo-paths">
<li class="demo-path"><span class="demo-name">As asked</span><span class="demo-v"><span class="demo-off">19.8 units</span><span class="demo-on">none free now, 19.8 short</span></span><span class="demo-off"><span class="demo-mark demo-fits">It fits</span></span><span class="demo-on"><span class="demo-mark demo-short">It does not fit</span></span></li>
<li class="demo-path demo-later"><span class="demo-name">Start in 4 weeks</span><span class="demo-v">19.8 units</span><span class="demo-mark demo-fits">It fits</span></li>
</ul>
<p class="demo-aside">The engine does not choose between these paths. It says what fits and what does not; the person who signs decides.</p>
<p class="demo-why demo-on">Supplier delay: Supplier 2 was late on 3 of 42 deliveries, 2 weeks each time. Here, what is on its way is assumed late as well.</p>
</div>
<div class="demo-scene">
<h2>A buyer wants to buy ahead</h2>
<p class="demo-item">SKU 1006, from Supplier 1</p>
<p class="demo-ask">Buy 13 weeks of sales at once: 110.5 units.</p>
<p class="demo-verdict"><span class="demo-mark demo-short">Brake</span> Your play takes cover to 177 days; the healthy ceiling is 90.</p>
<ul class="demo-facts">
<li>Today it covers 86 days, counting what is on its way.</li>
<li>The healthy ceiling is the excess threshold the monitors use: 90 days.</li>
<li>A new order takes <span class="demo-off">21 days, on the promised lead time.</span><span class="demo-on">35 days, counting the delay.</span></li>
</ul>
<h3>Paths, in the engine’s order</h3>
<ul class="demo-paths">
<li class="demo-path demo-best"><span class="demo-name">Do not buy now</span><span class="demo-v">no order, 86 days</span><span class="demo-mark demo-fits">Recommended</span></li>
<li class="demo-path"><span class="demo-name">Buy up to the healthy ceiling</span><span class="demo-v">5.2 units, 90 days</span></li>
<li class="demo-path"><span class="demo-name">Split it into two deliveries</span><span class="demo-v">55.2 units, 131 days</span><span class="demo-mark demo-over">Over the ceiling</span></li>
<li class="demo-path"><span class="demo-name">Your play</span><span class="demo-v">110.5 units, 177 days</span><span class="demo-mark demo-over">Over the ceiling</span></li>
</ul>
<p class="demo-aside">The engine ranks the paths in money; here they show in units and days of cover.</p>
<p class="demo-why demo-on">Supplier delay: Supplier 1 was late on 15 of 67 deliveries, 2 weeks each time. With the delay, the lead time goes from 21 to 35 days, and the answer does not change.</p>
</div>
</div>
<p class="demo-sign">A person signs. The brake does not block, and this demo signs nothing.</p>
<p class="demo-rule">A fixed rule picks each item. The promotion: the best seller among the items that stop fitting when the delay is on. The purchase: the item with the most cover, counting what is on its way.</p>
</section>

<div class="radar-bar">
<p>Prefer a three-dimensional warehouse view showing excess boxes on the aisle, empty shelves and slow supplier lead times, or the <a href="https://esstipi-debug.github.io/narvi-demo-3d/slides.pdf">illustrated slides (PDF)</a>?</p>
<a class="btn btn-ghost" href="https://esstipi-debug.github.io/narvi-demo-3d/">Open the visual floor studio</a>
</div>

<div class="radar-bar">
<p>Prefer a short illustrated guide in plain Spanish explaining the record gap, deterministic math and human sign-off through a nautical chart and harbor lock?</p>
<a class="btn btn-ghost" href="https://esstipi-debug.github.io/narvi-demo-guide/">Open the illustrated visual guide (ES)</a>
</div>

This is the sequence I set up when I deploy: inventory has its say before the promise goes out, not after the shortfall shows up.
