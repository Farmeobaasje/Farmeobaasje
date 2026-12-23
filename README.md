<p><a href="https://terryvandenende.nl/"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-small-dark.svg"><source media="(max-width: 600px)" srcset="assets/hero-small-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" alt="Terry van den Ende, Almere, the Netherlands. I used to build with my hands. Now I build with code." width="100%" align="top"></picture></a><a href="https://github.com/Farmeobaasje/PocketFold"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/pocketfold-small-dark.svg"><source media="(max-width: 600px)" srcset="assets/pocketfold-small-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/pocketfold-dark.svg"><img src="assets/pocketfold-light.svg" alt="Floor 3, PocketFold: nine handhelds and consoles in one browser tab." width="100%" align="top"></picture></a><a href="https://github.com/Farmeobaasje/NightShift"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/nightshift-small-dark.svg"><source media="(max-width: 600px)" srcset="assets/nightshift-small-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/nightshift-dark.svg"><img src="assets/nightshift-light.svg" alt="Floor 2, NightShift: a local AI model builds your project, and every round is checked." width="100%" align="top"></picture></a><a href="https://github.com/Farmeobaasje/bestek"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/bestek-small-dark.svg"><source media="(max-width: 600px)" srcset="assets/bestek-small-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/bestek-dark.svg"><img src="assets/bestek-light.svg" alt="Floor 1, Bestek: interviews you about your idea and writes the spec." width="100%" align="top"></picture></a><a href="https://github.com/Farmeobaasje/KittenHATS"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/kittenhats-small-dark.svg"><source media="(max-width: 600px)" srcset="assets/kittenhats-small-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/kittenhats-dark.svg"><img src="assets/kittenhats-light.svg" alt="Foundation, KittenHATS: a child-friendly start screen that runs before the firmware." width="100%" align="top"></picture></a></p>

<p align="center">
  <a href="https://terryvandenende.nl/pocketfold/"><b>Play PocketFold</b></a> ·
  <a href="https://terryvandenende.nl/"><b>Website</b></a> ·
  <a href="https://www.linkedin.com/in/terry-van-den-ende-774130152/"><b>LinkedIn</b></a><br>
  <sub>Every floor is a link. Go inside.</sub>
</p>

## Behind the walls

### [PocketFold](https://github.com/Farmeobaasje/PocketFold)

Emulators compiled to WebAssembly run nine systems in the browser, from Game Boy to PS Vita. The site is plain JavaScript and PHP, without a framework or a package manager. On a half-folded phone the picture and the buttons line up with the hinge. The Windows version is a small C# window that serves the same page from inside the PC, so games and saves never leave the device.

<a href="https://github.com/Farmeobaasje/PocketFold"><img src="https://raw.githubusercontent.com/Farmeobaasje/PocketFold/main/docs/images/demo.webp" alt="Star Chime, the GBA game I made, played on a foldable and on a regular phone" width="100%"></a>

<sub>Star Chime, the GBA game I made, on a foldable and on a regular phone. [Play it in your browser](https://terryvandenende.nl/pocketfold/).</sub>

### [NightShift](https://github.com/Farmeobaasje/NightShift)

A local model writes the code, and it doesn't get to grade its own work. After every round NightShift starts a clean Docker container without internet and runs the build, the tests and a real browser. What fails goes back to the model, and every round is saved in the run's own Git history. Release candidate, Windows.

### [Bestek](https://github.com/Farmeobaasje/bestek)

In Dutch construction, the *bestek* is the document that contractors build from. This one is for software: an interview goes in; requirements, architecture and rules for Cline, Cursor or Claude Code come out. Fixed generators do the writing where they can, with AI for the complex cases. There is no backend, so projects stay in your browser.

### [KittenHATS](https://github.com/Farmeobaasje/KittenHATS)

A bare-metal C program for a modified Nintendo Switch that starts before the firmware. Children get one big button. Maintenance sits behind a PIN, checked as a salted SHA-256 hash by the processor's own security engine. The whole program is 127,625 bytes.

Also in Kotlin and Jetpack Compose: [Codecraft](https://github.com/Farmeobaasje/Codecraft), a GitHub explorer for Android, and [MatchMind](https://github.com/Farmeobaasje/MatchMind), football data with AI analysis.

<p><a href="https://github.com/Farmeobaasje?tab=repositories"><picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/log-small-dark.svg"><source media="(max-width: 600px)" srcset="assets/log-small-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/log-dark.svg"><img src="assets/log-light.svg" alt="Site log: my latest public commits, and the languages in my public repositories." width="100%" align="top"></picture></a></p>

<sub>This page is code too. [One Python script](build.py) without dependencies draws the building as animated SVG, and a [GitHub Action](.github/workflows/site-log.yml) updates the site log every day from my public commits.</sub>

## The builder

I worked in construction for years before I taught myself to program with the help of AI tools. I still work the same way: start from a clear plan, and check the work before you hand it over. AI helps me with research, code and review. The decisions, the testing and the final check are mine.

I'm open to work in software development, automation, developer tooling, prototyping and embedded systems. Reach me on [LinkedIn](https://www.linkedin.com/in/terry-van-den-ende-774130152/) or through [my website](https://terryvandenende.nl/).
