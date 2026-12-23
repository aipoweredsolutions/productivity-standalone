
    /* ===== Demo version: changes last until the browser is closed; backups and sync come with the full app ===== */
    var DEMO_SHOP_URL = 'https://www.etsy.com/listing/4620010933/life-productivity-planner-adhd-friendly';
    var DEMO_LOCKED_ACTIONS = ['export-json', 'import-json', 'sync-create', 'sync-existing', 'sync-now', 'sync-chip', 'sync-disconnect', 'sync-manual-save', 'sync-manual-load', 'sync-restore'];
    function openDemoShop() { window.open(DEMO_SHOP_URL, '_blank', 'noopener'); }
    function showDemoLockedToast() {
      var region = document.getElementById('toastRegion');
      Array.prototype.forEach.call(region.querySelectorAll('.demo-toast'), function (toast) { toast.remove(); });
      showActionToast('Available in the full app', 'Backups and sync between devices are turned off in this demo.', 'Buy on Etsy', openDemoShop);
      var toast = region.lastElementChild;
      if (!toast) return;
      toast.classList.add('demo-toast');
      var mark = toast.querySelector('span[aria-hidden]');
      if (mark) mark.innerHTML = iconSvg('info');
    }
    var demoBaseHandleAction = handleAction;
    handleAction = function (action, element) {
      if (DEMO_LOCKED_ACTIONS.indexOf(action) !== -1) return showDemoLockedToast();
      return demoBaseHandleAction(action, element);
    };
