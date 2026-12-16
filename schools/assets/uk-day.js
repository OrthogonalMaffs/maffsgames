/* The UK day (canon §7.1.6; contract UK-DAY, 14 Dec 2026).
   Every daily mode reads the UK day through this file and nowhere else: its content and its day turn over at
   midnight in Europe/London for everyone, whatever the device's own time zone or clock setting says. A daily game
   loads this before its own script and calls MaffsDay.ukDate() with no argument; check-site.py's clock-seed scan
   has no per-game exceptions for daily games, so a page that works the day out for itself fails the Gate.
   No dependencies. Dates are "YYYY-MM-DD" text. */
(function () {
  'use strict';

  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function asDate(when) { return when == null ? new Date() : (when instanceof Date ? when : new Date(when)); }
  function utcMs(date) { var p = date.split('-'); return Date.UTC(+p[0], +p[1] - 1, +p[2]); }

  // The calendar date in Europe/London at an instant (a Date or ms; omitted = now).
  // Where time zones are unsupported: the device's own date.
  function ukDate(when) {
    var t = asDate(when);
    try {
      var o = {};
      new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/London', year: 'numeric', month: '2-digit', day: '2-digit' })
        .formatToParts(t).forEach(function (p) { o[p.type] = p.value; });
      if (o.year && o.month && o.day) return o.year + '-' + o.month + '-' + o.day;
    } catch (e) { /* no time-zone support: the device's own date */ }
    return t.getFullYear() + '-' + pad2(t.getMonth() + 1) + '-' + pad2(t.getDate());
  }

  // The UK date as numbers: m is 1 to 12.
  function ukParts(when) {
    var p = ukDate(when).split('-');
    return { y: +p[0], m: +p[1], d: +p[2] };
  }

  // A date n days on (n may be negative): calendar arithmetic in UTC, so no clock change moves it.
  function addDays(date, n) {
    var t = new Date(utcMs(date) + n * 86400000);
    return t.getUTCFullYear() + '-' + pad2(t.getUTCMonth() + 1) + '-' + pad2(t.getUTCDate());
  }

  // Whole days from date a to date b (b minus a).
  function daysBetween(a, b) { return Math.round((utcMs(b) - utcMs(a)) / 86400000); }

  // Milliseconds from an instant (omitted = now) to the next UK midnight, right on both clock-change days.
  // UK midnight is 00:00 UTC in winter and 23:00 UTC the evening before in summer: take whichever of the two
  // is the first instant whose UK date is the next day.
  function msToNextDay(when) {
    var t = asDate(when), next = ukDate(t), cand, ms;
    next = addDays(next, 1);
    var p = next.split('-');
    if (ukDate(new Date(utcMs(next) - 3600000)) === next) cand = utcMs(next) - 3600000;
    else cand = utcMs(next);
    ms = cand - t.getTime();
    if (ms > 0 && ms <= 90000000) return ms;
    // No time-zone support (the date above was the device's own): the device's next midnight.
    return new Date(+p[0], +p[1] - 1, +p[2]).getTime() - t.getTime();
  }

  window.MaffsDay = { ukDate: ukDate, ukParts: ukParts, addDays: addDays, daysBetween: daysBetween, msToNextDay: msToNextDay };
})();
