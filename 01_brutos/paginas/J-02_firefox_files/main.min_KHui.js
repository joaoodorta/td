jQuery('#scroll-top').click(function (e) {
    e.preventDefault();
    jQuery('html, body').animate({scrollTop: 0}, {
        'duration': 600,
        'done': function(){
            jQuery('.skiptocontent a').focus();
        }
    });
    return false;
});

function isMobile() {
	if( navigator.userAgent.match(/Android/i) ||
		navigator.userAgent.match(/webOS/i) ||
		navigator.userAgent.match(/iPad/i) ||
		navigator.userAgent.match(/iPhone/i) ||
		navigator.userAgent.match(/iPod/i)
		){
			return true;
	}
}
	
jQuery(document).ready(function () {
    var cookie = getCookie('gdprConsent');
    var state = (typeof cookie == 'string' && cookie == 1);
    if (state) {
        (function () {
            var ga = document.createElement('script');
            ga.type = 'text/javascript';
            ga.async = true;
            ga.src = 'https://www.googletagmanager.com/gtag/js?id=UA-43800007-1';
            document.body.appendChild(ga);
            window.dataLayer = window.dataLayer || [];

            function gtag() {
                dataLayer.push(arguments);
            }

            gtag('js', new Date());
            gtag('config', 'UA-43800007-1');
        })();
    } else {
        jQuery('.privacy').show();
        jQuery('.privacy button').on('click', function () {
            jQuery('.privacy').slideUp(200, function () {
                jQuery(this).hide();
            });
            setCookie('gdprConsent', 1, 180);
        });
    }

    // jQuery('#btn-navbar').toggle(
    //     function () {
    //         jQuery('#btn-navbar').addClass('open');
    //         jQuery('#topmenu-navbar').addClass('svp-open');
    //         jQuery('.header .breadline').addClass('nm');
    //     }, function () {
	// 		jQuery('#btn-navbar').removeClass('open');
    //         jQuery('#topmenu-navbar').removeClass('svp-open');
    //         jQuery('.header .breadline').removeClass('nm');
    //     }
    // );

    // Upgrade
    jQuery( "#btn-navbar" ).on( "click", function() {
        if(jQuery('#btn-navbar').hasClass('open')){
            jQuery('#btn-navbar').removeClass('open');
            jQuery('#topmenu-navbar').removeClass('svp-open');
            jQuery('.header .breadline').removeClass('nm');
        }
        else {
            jQuery('#btn-navbar').addClass('open');
            jQuery('#topmenu-navbar').addClass('svp-open');
            jQuery('.header .breadline').addClass('nm');
        }        
    });
    // jQuery('#topmenu-navbar div.nav ul.nav > li').on('mouseover',function(){
    //     jQuery(this).find('> ul.nav-child').show();
    // });
    // jQuery('#topmenu-navbar div.nav ul.nav > li').on('mouseout',function(){
    //     jQuery(this).find('> ul.nav-child').hide();
    // });

    updateNCAContactSubjectCountdown();
    updateNCAContactMessageCountdown();

    jQuery('#jform_contact_emailmsg')
        .change(updateNCAContactSubjectCountdown)
        .keyup(updateNCAContactSubjectCountdown);

    jQuery('#jform_contact_message')
        .change(updateNCAContactMessageCountdown)
        .keyup(updateNCAContactMessageCountdown);

    var searchRoleStatus = jQuery('.search-results-info[role]');
    if (searchRoleStatus.length > 0) {
        searchRoleStatus.focus();
    }
	
	// Menu on hover set parent colour
	jQuery('.main-menu-collapse-sign').hover(
	  function(){
		  if(!jQuery(this).parent().hasClass('active')){
			jQuery(this).parent().css({'background-color': "#3c3b3b"});
			jQuery(this).parent().children('a').css({'color': "#FFFFFF"});
		  }
	  },
	  function(){
		  //console.log('1-',jQuery(this).attr('aria-expanded')); && jQuery(this).attr('aria-expanded') == 'true'
		  if(!jQuery(this).parent().hasClass('active')){
			jQuery(this).parent().css({'background-color': "#FFFFFF"});
			jQuery(this).parent().children('a').css({'color': "#000000"});
		  }
	  }
	);
	
	jQuery('#topmenu-navbar .nav .menu > li > a').hover(
	  function(){
		  if(!jQuery(this).parent().hasClass('active')){
			jQuery(this).css({'color': "#FFFFFF"});
		  }
	  },
	  function(){
		  if(!jQuery(this).parent().hasClass('active')){
			jQuery(this).css({'color': "#000000"});
		  }
	  }
	);
	
});

jQuery('[data-fancybox]').fancybox({
    youtube: {
        controls: 1,
        showinfo: 1
    }
});

function updateNCAContactSubjectCountdown() {
    if (jQuery('#jform_contact_emailmsg').val() !== undefined) {
        var remaining = 50 - jQuery('#jform_contact_emailmsg').val().length;
        jQuery('#ncacontact-subject-countdown').text(remaining + ' characters remaining');
    }
}

function updateNCAContactMessageCountdown() {
    if (jQuery('#jform_contact_message').val() !== undefined) {
        var remaining = 2000 - jQuery('#jform_contact_message').val().length;
        jQuery('#ncacontact-message-countdown').text(remaining + ' characters remaining');
    }
}

function focusOrSubmitHeaderForm() {
    var field = document.forms["header-search"]["searchword"].value;

    if (field === null || field === "" || field === " ") {
        document.getElementById('mod-search-searchword93').focus();
    }
    else {
        document.getElementById('header-search').submit();
    }
}

function setCookie(name, value, days) {
    var expires = "";
    if (days) {
        var date = new Date();
        date.setTime(date.getTime() + (days * 24 * 60 * 60 * 1000));
        expires = "; expires=" + date.toUTCString();
    }
    document.cookie = name + "=" + (value || "") + expires + "; path=/";
}

function getCookie(name) {
    var nameEQ = name + "=";
    var ca = document.cookie.split(';');
    for (var i = 0; i < ca.length; i++) {
        var c = ca[i];
        while (c.charAt(0) == ' ') c = c.substring(1, c.length);
        if (c.indexOf(nameEQ) == 0) return c.substring(nameEQ.length, c.length);
    }
    return null;
}

function eraseCookie(name) {
    document.cookie = name + '=; Max-Age=-99999999;';
}

/*
 * DocMan search filters (Category, Tags): make each Select2 multi-select one control.
 *
 * WHY
 * Select2 4.0 multi-selects put a tabbable search <input> INSIDE a non-tabbable
 * wrapper (span.select2-selection, tabindex="-1"). axe reports the pair as
 * overlapping targets ("Is this a target?", WCAG 2.2 SC 2.5.8). Moving the search
 * box into the dropdown leaves the field as a single focusable control.
 *
 * WHAT IT DOES
 * 1. Re-creates each filter with the settings DocMan gave it, but with the search
 *    box in the dropdown instead of inside the field.
 * 2. Keeps the keyboard behaviour the old inline search box had:
 *    - typing a letter on the field opens the list and starts filtering;
 *    - ArrowDown/ArrowUp open the list (instead of scrolling the page);
 *    - Backspace/Delete removes the last selected tag (only that tag, also on
 *      Category, where Select2 would otherwise clear every tag);
 *    and announces each removal to screen readers.
 * 3. Names the field and the dropdown search box after the filter's label, tells
 *    assistive technology the popup is a list, and links the field to it while open.
 * 4. Sends focus from the hidden <select> to the field, so clicking the visible
 *    label lands on the control people can see.
 * 5. Styles: readable placeholder text (7:1), a keyboard focus outline on the
 *    field, and a visible border, focus outline and 16px text (no iOS zoom) on the
 *    dropdown search box.
 *
 * HOW TO USE
 * - Test: paste the whole file into the browser console on a page with the DocMan
 *   search form. Reload the page to undo.
 * - Deploy: load it from the site template, after DocMan's scripts. It waits for
 *   the page to finish loading, so DocMan has already set up Select2.
 * Safe to run more than once, and does nothing on pages without these filters.
 * Written against Select2 4.0.13, the version DocMan bundles.
 */
(function () {
  'use strict';

  var FILTER_IDS = ['category', 'tags'];
  var NS = '.slA11y';               // event namespace: re-running replaces our handlers instead of stacking them
  var STYLE_ID = 'sl-select2-a11y';
  var LIVE_ID = 'sl-select2-live';  // screen-reader announcements
  var SEARCH_PROMPT = 'Type to filter the list';

  // DocMan settings carried over when a filter is re-created. Only these are
  // honoured; add a key here if DocMan starts using another.
  var CARRIED_OPTIONS = [
    'allowClear', 'theme', 'width', 'placeholder', 'closeOnSelect', 'tags',
    'tokenSeparators', 'dropdownParent', 'maximumSelectionLength',
    'minimumInputLength', 'maximumInputLength'
  ];

  function addPageFurniture($) {
    if (!document.getElementById(STYLE_ID)) {
      // Added from script so it lands after the Select2 theme stylesheet and is not overridden.
      $('<style id="' + STYLE_ID + '">').text([
        // "- Select -" / "All Tags" placeholder: the theme's #999 is 2.84:1 on white; #595959 is 7:1.
        '.select2-container--bootstrap .select2-selection--multiple .select2-selection__placeholder{color:#595959}',
        // Keyboard focus on the field: a clear outline (the theme only darkens the border slightly).
        '.select2-container--bootstrap .select2-selection--multiple:focus-visible{outline:3px solid #212121;outline-offset:1px}',
        // Search box in the dropdown: the theme's #ccc border is 1.61:1 (#555555 is 7.46:1), it had no
        // visible focus indicator, and 16px text stops iOS Safari zooming the page when it takes focus.
        '.select2-container--bootstrap .select2-search--dropdown .select2-search__field{border:2px solid #555555;font-size:16px}',
        '.select2-container--bootstrap .select2-search--dropdown .select2-search__field:focus{outline:3px solid #212121;outline-offset:1px}',
        // Announcement region: read out, never seen.
        '#' + LIVE_ID + '{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}'
      ].join('')).appendTo('head');
    }
    if (!document.getElementById(LIVE_ID)) {
      $('<div id="' + LIVE_ID + '" aria-live="polite"></div>').appendTo('body');
    }
  }

  function announce($, text) {
    // Cleared first so the same sentence twice in a row is still read out.
    $('#' + LIVE_ID).text('');
    window.setTimeout(function () { $('#' + LIVE_ID).text(text); }, 50);
  }

  function makeAccessible($, id, S2) {
    var $select = $('select[id="' + id + '"]');
    var instance = $select.data('select2');
    // Only DocMan's multi-selects: a single-select would not behave like a tag list.
    if (!$select.length || !instance || !$select.prop('multiple')) return;

    var current = instance.options.options;
    var options = {};
    CARRIED_OPTIONS.forEach(function (key) {
      if (current[key] != null) options[key] = current[key];
    });

    // Dropdown WITH its own search box (Select2's default for multi-selects has none).
    var dropdown = S2.Utils.Decorate(S2.Dropdown, S2.DropdownSearch);
    if (options.closeOnSelect !== false) dropdown = S2.Utils.Decorate(dropdown, S2.CloseOnSelect);
    dropdown = S2.Utils.Decorate(dropdown, S2.AttachBody);

    // The field WITHOUT the inline search box. Decorated the way Select2 itself does it:
    // Placeholder only when there is one (it throws without), clear-all only when allowed.
    var selection = S2.MultipleSelection;
    if (options.placeholder != null) selection = S2.Utils.Decorate(selection, S2.Placeholder);
    if (options.allowClear) selection = S2.Utils.Decorate(selection, S2.AllowClear);
    selection = S2.Utils.Decorate(selection, S2.EventRelay);

    if (instance.isOpen()) instance.close(); // a list opened before this ran would otherwise be left orphaned
    $select.select2('destroy');
    $select.select2($.extend(options, { dropdownAdapter: dropdown, selectionAdapter: selection }));
    instance = $select.data('select2');

    var $field = $select.next('.select2').find('.select2-selection');
    var $search = instance.dropdown.$search; // created with the dropdown, attached when it opens
    var label = $('label[for="' + id + '"]').first().text().trim()
      || $select.closest('.form-group, div').find('label').first().text().trim();

    // The field is now the control people tab to: name it after the label, and say the popup is a list.
    $field.attr({ 'aria-label': label, 'aria-haspopup': 'listbox' });
    if ($search && $search.length) {
      $search.attr({ 'aria-label': label, placeholder: SEARCH_PROMPT });
    }

    // Backspace/Delete with "allow clear" on: Select2 clears EVERY tag and opens the list.
    // Our handler below removes just the last one instead.
    if (typeof instance.selection._handleKeyboardClear === 'function') {
      instance.selection._handleKeyboardClear = function () {};
    }

    // Clicking the visible <label for="..."> focuses the hidden <select>, where arrow keys and
    // typing would change the filter with nothing focused on screen. Send focus to the field.
    $select.off('focus' + NS).on('focus' + NS, function () {
      if (!instance.isOpen()) $field.trigger('focus');
    });

    // DocMan binds a close handler that focuses the hidden <select>; remove it (Select2 already
    // returns focus to the field on close). This also removes any other un-namespaced close handler.
    // While open, point aria-controls at the list (Select2 sets only aria-owns; axe requires aria-controls).
    // axe then lists it as "needs review" while open, asking a person to confirm the list exists: it does.
    $select.off('select2:close').off('select2:open' + NS)
      .on('select2:open' + NS, function () {
        var owns = $field.attr('aria-owns');
        if (owns) $field.attr('aria-controls', owns);
      })
      .on('select2:close' + NS, function () {
        $field.removeAttr('aria-controls');
      });

    $field.off('keydown' + NS).on('keydown' + NS, function (e) {
      if (instance.isOpen() || e.ctrlKey || e.metaKey || e.altKey) return;

      // Arrow keys open the list, as they do on a native select, rather than scrolling the page.
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        $select.select2('open');
        return;
      }

      // Typing a character opens the list and starts filtering with it, as typing into the
      // old inline search box did. (Space is left to Select2, which opens the list.)
      if ($search && e.key && e.key.length === 1 && e.key !== ' ') {
        e.preventDefault();
        $select.select2('open');
        $search.val(e.key).trigger('input');
        return;
      }

      // Backspace/Delete removes the last selected tag and says so. (Select2's own
      // select2:unselect events do not fire for this removal; nothing on the page listens to them.)
      if (e.key === 'Backspace' || e.key === 'Delete') {
        var values = $select.val() || [];
        if (!values.length) return;
        e.preventDefault();
        var removed = $select.find('option').filter(function () {
          return this.value === values[values.length - 1];
        }).first().text();
        $select.val(values.slice(0, -1)).trigger('change');
        $field.trigger('focus');
        var left = values.length - 1;
        announce($, 'Removed ' + removed + '. ' + (left ? left + ' selected.' : 'None selected.'));
      }
    });
  }

  function run() {
    var $ = window.kQuery; // DocMan loads its own jQuery as kQuery
    if (!$ || !$.fn.select2 || !$.fn.select2.amd) return;

    var load = $.fn.select2.amd.require; // Select2's own module loader; the single-name form is synchronous
    var S2;
    try {
      S2 = {
        Utils: load('select2/utils'),
        Dropdown: load('select2/dropdown'),
        AttachBody: load('select2/dropdown/attachBody'),
        DropdownSearch: load('select2/dropdown/search'),
        CloseOnSelect: load('select2/dropdown/closeOnSelect'),
        MultipleSelection: load('select2/selection/multiple'),
        Placeholder: load('select2/selection/placeholder'),
        AllowClear: load('select2/selection/allowClear'),
        EventRelay: load('select2/selection/eventRelay')
      };
    } catch (err) {
      if (window.console) console.error('DocMan filters: this Select2 build is not the one this script expects', err);
      return;
    }

    addPageFurniture($);
    FILTER_IDS.forEach(function (id) {
      // One filter failing must not stop the other.
      try {
        makeAccessible($, id, S2);
      } catch (err) {
        if (window.console) console.error('DocMan filters: could not update #' + id, err);
      }
    });
  }

  if (document.readyState === 'complete') {
    run();
  } else {
    window.addEventListener('load', run);
  }
})();