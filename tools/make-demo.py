#!/usr/bin/env python3
"""Makes the free demo from this app.

Usage, with both repositories in the same folder:

    python3 tools/make-demo.py ../productivity-app/index.html

It reads index.html from this repository (the full app), switches on the demo settings below,
adds demo.css and demo.js from this folder, and writes the demo to the path you give.

The demo:
- keeps changes only until the browser is closed (sessionStorage instead of localStorage);
- never opens the on-device recovery database, so it can't read or overwrite a full-app
  workspace or sync file if both are hosted on the same website;
- is not installable: no offline script, no manifest, no home screen icon and no install code;
- turns off backups, restore and sync (they show an "Available in the full app" message);
- starts with the example workspace and shows a banner that links to the Etsy listing.

If the app's code changes so that a step no longer matches, the script stops and names that step.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / 'index.html'
if len(sys.argv) != 2:
    sys.exit('Usage: python3 tools/make-demo.py OUTPUT_FILE   (for example ../productivity-app/index.html)')
OUT = Path(sys.argv[1]).resolve()
if OUT == SRC.resolve():
    sys.exit('Refusing to overwrite the full app. Choose a different output file.')
SHOP = 'https://www.etsy.com/listing/4620010933/life-productivity-planner-adhd-friendly'
LINK = 'href="' + SHOP + '" target="_blank" rel="noopener"'
NEW_TAB = '<span class="sr-only"> (opens in a new tab)</span>'

s = SRC.read_text(encoding='utf-8')


def rep(old, new, count=1):
    global s
    found = s.count(old)
    if found != count:
        sys.exit('DEMO PATCH FAILED: expected %d match(es), found %d: %r' % (count, found, old[:90]))
    s = s.replace(old, new)


# 1. Not installable. Remove the install code (offline script, manifest, install button and prompts,
#    Apple Home Screen notice) and the home screen tags. Nothing in the demo offers to install it.
start = s.index('    /* ===== Installable app (PWA).')
end = s.index('    /* Charts: every canvas gets a "View as table" alternative */')
s = s[:start] + s[end:]
rep("      if (action === 'install-app') return installApp();\n", '')
rep('      const safariTab=isSafariTabAtRisk();\n', '      const safariTab=false;\n')
rep("      else if(safariTab)message.textContent='On Apple devices, the browser can erase this planner’s data if you don’t open it for about a week. "
    "Add it to your Home Screen (iPhone, iPad) or Dock (Mac) to keep it safe. Settings → About & help shows how.';\n", '')
rep('  <meta name="mobile-web-app-capable" content="yes">\n'
    '  <meta name="apple-mobile-web-app-title" content="Planner">\n'
    '  <meta name="apple-mobile-web-app-status-bar-style" content="default">\n'
    '  <link rel="apple-touch-icon" href="icons/apple-touch-icon.png">\n', '')

# 2. Changes last only for the browser session.
rep('localStorage', 'sessionStorage', 22)

# 3. Never touch the on-device recovery database. It also holds the sync file handle and the pre-sync copy.
rep('function openLocalBackupDatabase() {\n',
    "function openLocalBackupDatabase() {\n      return Promise.reject(new Error('The demo keeps nothing on this device.'));\n")
rep('function saveIndexedBackup(snapshot) {\n', 'function saveIndexedBackup(snapshot) {\n      return;\n')
rep('async function refreshIndexedBackupStatus() {\n', 'async function refreshIndexedBackupStatus() {\n      return;\n')
rep('async function recoverIndexedBackup() {\n', 'async function recoverIndexedBackup() {\n      return;\n')
rep("    if(firstRun&&navigator.storage&&typeof navigator.storage.persist==='function'){\n"
    "      navigator.storage.persist().catch(error=>console.warn('Persistent storage request failed:',error));\n    }\n", '')

# 4. No sync, no backup reminder and none of the full app's storage warnings.
rep('    setTimeout(startSync, 400);\n', '')
rep('backupReminder.hidden = itemCount < 20 || !backupDue || snoozedUntil > TODAY();', 'backupReminder.hidden = true;')
rep("const fileOrigin=location.protocol==='file:';", 'const fileOrigin=false;')

# 5. Banner, wording and links to the full app.
rep('<title>Productivity Planner</title>', '<title>Productivity Planner (demo)</title>')
rep('<meta name="description" content="Productivity Planner — your private, offline-first personal productivity workspace.">',
    '<meta name="description" content="Try Productivity Planner free in your browser: tasks, projects, goals, habits, finances, wellbeing, notes and a vision board.">')
rep("document.title = focusTimer.started ? formattedTime + ' · Productivity Planner' : 'Productivity Planner';",
    "document.title = focusTimer.started ? formattedTime + ' · Productivity Planner (demo)' : 'Productivity Planner (demo)';")
rep('<main class="main">\n',
    '<main class="main">\n      <div class="demo-banner" role="region" aria-label="Demo notice"><p><strong>This is a demo.</strong> '
    'Your data clears when you close the browser. For the full experience, <a ' + LINK + '>purchase the app on Etsy' + NEW_TAB + '</a>.</p></div>\n')
rep('<span>Local-first · v', '<span>Demo · v')
# Text that suggests data is kept, or points to backups that are switched off here.
rep('Every amount here is entered by you and stays in this browser.', 'Every amount here is entered by you.')
rep('Choose any month to revisit your records across years. Your history stays on this device.', 'Choose any month to revisit your records across years.')
rep('<p>Preferences stay on this device and never leave your workspace.</p>', '<p>Try any setting. Changes last until you close the browser.</p>')
rep("'This removes every task, note, entry and record on this device. Download a backup first if you might want them back.'",
    "'This removes every task, note, entry and record in this demo.'")
rep('<p>Welcome! Everything you add stays private in this browser. You can start with an empty workspace or explore with example data first.</p>',
    '<p>Welcome to the demo! Try anything you like. Your changes clear when you close the browser.</p>')
rep('<input type="radio" name="start" value="blank" checked>', '<input type="radio" name="start" value="blank">')
rep('<input type="radio" name="start" value="sample">', '<input type="radio" name="start" value="sample" checked>')
rep('<div class="setting-row"><div><h4>Data safety</h4><p id="dataSummary">Your workspace is stored locally in this browser.</p>'
    '<p id="localRecoveryStatus" class="muted">Preparing an on-device recovery copy…</p><p id="lastBackupLabel" class="muted"></p>'
    '<p class="muted">Browser storage stays on this device. Use Back up JSON (or the download icon in the top bar) to save a copy regularly; clearing site data can erase both local copies.</p></div>',
    '<div class="setting-row"><div><h4>Data in this demo</h4><p id="dataSummary">Your changes are kept only until you close the browser.</p>'
    '<p id="localRecoveryStatus" class="muted" hidden></p><p id="lastBackupLabel" class="muted" hidden></p>'
    '<p class="muted">Backups, restore and sync between devices come with the <a class="demo-link" ' + LINK + '>full app on Etsy' + NEW_TAB + '</a>.</p></div>')
rep('<input id="syncFileInput" type="file" accept=".json,application/json" hidden></div>',
    '<input id="syncFileInput" type="file" accept=".json,application/json" hidden></div>'
    '<div class="setting-row"><div><h4>Sync between devices</h4><p>In the full app, you can share your planner between devices with a sync file kept in a cloud folder you already use. Sync is turned off in this demo.</p></div>'
    '<a class="button-ghost" ' + LINK + '>See the full app<span class="sr-only"> on Etsy (opens in a new tab)</span></a></div>')
rep('<div class="setting-row"><div><h4>Back up</h4><p>Use the download icon in the top bar or Back up JSON, and keep the downloaded file somewhere safe. Back up regularly, especially before changing devices.</p></div></div>',
    '<div class="setting-row"><div><h4>Back up</h4><p>In the full app, use the download icon in the top bar or Back up JSON to save a copy of your planner. Backups are turned off in this demo.</p></div></div>')
rep('<div class="setting-row"><div><h4>Restore</h4><p>Choose “Restore JSON” in Data &amp; backups and select a backup file. Restoring replaces the current workspace, so export a fresh backup first.</p></div>'
    '<button class="button-ghost" type="button" data-action="import-json">Restore backup</button></div>',
    '<div class="setting-row"><div><h4>Restore</h4><p>In the full app, choose Restore JSON in Data &amp; backups to bring back a saved copy. Restore is turned off in this demo.</p></div></div>')
rep('<div class="setting-row" id="installRow"><div><h4 id="installTitle">Install tips</h4><p id="installTipsText">This app works fully offline once the file is saved on your device. '
    'Open it in your browser. Bookmark it for quick access. Your data is stored in this browser, so back up regularly with Back up JSON.</p></div><div id="installAppAction"></div></div>',
    '<div class="setting-row" id="fullAppRow"><div><h4>Get the full app</h4><p>This is the demo. '
    'The full app keeps your data saved on your device, works offline, and includes backups, restore and sync between devices.</p></div>'
    '<div><a class="button-primary" ' + LINK + '>Buy on Etsy' + NEW_TAB + '</a></div></div>')
rep('<div class="setting-row"><div><h4>Support</h4><p>Need help? Send a message through your Etsy order page.</p></div></div>',
    '<div class="setting-row"><div><h4>Questions?</h4><p>Message the shop on <a class="demo-link" ' + LINK + '>Etsy' + NEW_TAB + '</a>.</p></div></div>')

# 6. Demo styles and script (the script runs after the friendly UI layer, so it wraps its action handler).
rep('  </style>\n</head>', (HERE / 'demo.css').read_text(encoding='utf-8') + '  </style>\n</head>')
rep("\n    setSidebarOpen(false);\n    document.getElementById('sidebarAppVersion')",
    (HERE / 'demo.js').read_text(encoding='utf-8') + "\n    setSidebarOpen(false);\n    document.getElementById('sidebarAppVersion')")

# Checks: no lasting storage, and nothing installable left behind.
for banned in ['localStorage', 'serviceWorker', 'beforeinstallprompt', 'appinstalled', 'manifest', 'apple-touch-icon',
               'apple-mobile-web-app', 'mobile-web-app-capable', 'icons/', 'Home Screen', 'Add to Dock', 'installApp', 'installPrompt']:
    if banned in s:
        sys.exit('DEMO PATCH FAILED: %r is still in the demo' % banned)
if 'indexedDB.open' not in s:
    sys.exit('DEMO PATCH FAILED: storage check')
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(s, encoding='utf-8')
print('Demo written to', OUT, '(%d bytes)' % len(s.encode('utf-8')))
