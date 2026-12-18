# Productivity Planner demo

A free demo of Productivity Planner that runs in the browser. Visitors can try everything: tasks, projects, goals, habits, finances, wellbeing, notes, journal and the vision board.

**Get the full app:** [Life Productivity Planner on Etsy](https://www.etsy.com/listing/4620010933/life-productivity-planner-adhd-friendly)

## How the demo differs from the full app

- A banner at the top says it's a demo and links to the Etsy listing.
- It starts with the example workspace (a fictional teacher's week). Visitors can switch to a blank one on the welcome screen.
- Changes are kept only until the browser is closed. Reloading the page keeps them, and a new tab starts fresh.
- Back up, Restore and Sync between devices show an "Available in the full app" message with a Buy on Etsy button.
- It can't be installed and doesn't work offline.
- Settings → About & help has a "Get the full app" button.

The demo never reads or changes data saved by the full app. That's true even if both are hosted on the same website.

## Files

| File | What it does |
| --- | --- |
| `index.html` | The whole demo in one file. |
| `icons/apple-touch-icon.png` | Icon used if someone adds the page to their home screen. |

## Hosting

Host this repository as a static site, for example on Cloudflare Pages or Netlify. There's no build step: set the build command to `exit 0` and the build output directory to `/`.

## Updating

The demo is made from the full app's `index.html` with the demo settings applied. When the full app changes, rebuild the demo and replace `index.html` here.

## License

For personal use only. No redistribution, resale, or repackaging.
