(() => {
  const data = window.SCENARIO_EVIDENCE;
  if (!data) return;

  const $ = id => document.getElementById(id);
  const section = $('scenario-evidence');
  const plot = $('ev-plot');
  const select = $('ev-case');
  const tabs = [...section.querySelectorAll('[data-view]')];
  const episodes = new Map(Object.values(data.episodes).flat().map(episode => [episode.id, episode]));
  const countries = new Intl.DisplayNames(['en'], {type: 'region'});
  const names = {AUT:'AT',BEL:'BE',BGR:'BG',HRV:'HR',CYP:'CY',CZE:'CZ',DNK:'DK',EST:'EE',FIN:'FI',FRA:'FR',DEU:'DE',GRC:'GR',HUN:'HU',IRL:'IE',ITA:'IT',LVA:'LV',LTU:'LT',LUX:'LU',MLT:'MT',NLD:'NL',POL:'PL',PRT:'PT',ROU:'RO',SVK:'SK',SVN:'SI',ESP:'ES',SWE:'SE',GBR:'GB'};
  const countryName = code => names[code] ? countries.of(names[code]) : code;
  const monthFormat = new Intl.DateTimeFormat('en-GB', {month: 'short', year: 'numeric', timeZone: 'UTC'});
  const dateFormat = new Intl.DateTimeFormat('en-GB', {day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC'});
  const time = value => Date.parse(value.length === 7 ? value + '-01' : value);
  const monthLabel = value => monthFormat.format(time(value));
  const dateLabel = value => dateFormat.format(time(value));
  const escape = value => String(value).replace(/[&<>"]/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[char]));
  const rounded = value => Math.abs(value) < 0.05 ? '0.0' : value.toFixed(1).replace('-', '−');
  const signed = value => (value >= 0.05 ? '+' : '') + rounded(value);
  const integer = value => String(value).replace('-', '−');
  const groupByCountry = rows => Object.entries(Object.groupBy(rows, row => countryName(row.country)))
    .sort(([a], [b]) => a.localeCompare(b));

  let view = 'waves';
  let context;
  let width = 0;
  let lastOptions = '';
  const selections = {S1: {}, E: {}, S2: {}};
  let active;

  function episodeLabel(episode) {
    if (context.scenario === 'S1') return dateLabel(episode.start);
    if (context.scenario === 'S2') return countryName(episode.country);
    const start = monthLabel(episode.start);
    return episode.start === episode.end ? start : start + ' – ' + monthLabel(episode.end);
  }

  function episodeOptions(rows) {
    const sorted = rows.map(row => ({...row, label: episodeLabel(row)}));
    const groups = groupByCountry(sorted);
    if (context.scenario === 'S2') return groups.flatMap(([, values]) => values);
    return groups.map(([label, values]) => ({label, rows: values}));
  }

  function layoutSubheading(heading, text, note) {
    $('ev-heading').textContent = heading;
    $('ev-subhead').textContent = text;
    $('ev-method').textContent = note;
  }

  function setLegend(items) {
    $('ev-legend').innerHTML = items.map(([style, text]) =>
      `<li><i class="ev-legend-${style}" aria-hidden="true"></i>${escape(text)}</li>`
    ).join('');
  }

  function setMetrics(items) {
    $('ev-metrics').hidden = !items.length;
    $('ev-metrics').innerHTML = items.map(([value, label]) =>
      `<div><dt>${escape(value)}</dt><dd>${escape(label)}</dd></div>`
    ).join('');
  }

  function setOptions(label, options, selected) {
    $('ev-case-group').hidden = !options.length;
    if (!options.length) return;
    $('ev-case-label').textContent = label;
    const option = row => `<option value="${escape(row.id)}">${escape(row.label)}</option>`;
    const html = options.map(group => group.rows
      ? `<optgroup label="${escape(group.label)}">${group.rows.map(option).join('')}</optgroup>`
      : option(group)
    ).join('');
    if (lastOptions !== html) {
      select.innerHTML = html;
      lastOptions = html;
    }
    select.value = selected;
  }

  function setReadout(text) {
    const readout = $('ev-readout');
    readout.hidden = !text;
    readout.textContent = text;
  }

  function empty(text) {
    plot.innerHTML = `<p class="ev-empty">${escape(text)}</p>`;
  }

  function frame(xMin, xMax, yMin, yMax, height = 300) {
    const left = 46;
    const right = width - 23;
    const top = 26;
    const bottom = height - 48;
    return {
      left, right, top, bottom, height,
      x: value => left + (value - xMin) / (xMax - xMin) * (right - left),
      y: value => bottom - (value - yMin) / (yMax - yMin) * (bottom - top),
    };
  }

  function line(x1, y1, x2, y2, css) {
    return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" class="${css}"/>`;
  }

  function label(x, y, text, anchor = 'start', css = '') {
    return `<text x="${x}" y="${y}" text-anchor="${anchor}" class="${css}">${escape(text)}</text>`;
  }

  function axes(f, yTicks, xTicks, yTitle, xTitle) {
    const grid = yTicks.map(tick => {
      const y = f.y(tick);
      return line(f.left, y, f.right, y, tick === 0 ? 'ev-zero' : 'ev-gridline')
        + label(f.left - 8, y + 4, integer(tick), 'end');
    }).join('');
    const ticks = xTicks.map(([value, text]) =>
      label(f.x(value), f.bottom + 18, text, 'middle')
    ).join('');
    return grid + ticks + label(f.left, 14, yTitle, 'start', 'ev-axis-title')
      + label((f.left + f.right) / 2, f.height - 4, xTitle, 'middle', 'ev-axis-title');
  }

  function svg(f, title, body) {
    return `<svg viewBox="0 0 ${width} ${f.height}" role="group" aria-label="${escape(title)}">${body}</svg>`;
  }

  function extent(values) {
    const largest = Math.max(9, ...values.map(Math.abs));
    const tick = largest > 50 ? 20 : largest > 23 ? 10 : 5;
    const bound = Math.ceil((largest + 0.5) / tick) * tick;
    const ticks = [];
    for (let value = -bound; value <= bound; value += tick) ticks.push(value);
    return {bound, ticks};
  }

  function dot(x, y, radius, id, title, css = '', keyboard = false) {
    const interaction = keyboard ? ` role="button" tabindex="0" aria-label="${escape(title)}"` : '';
    return `<circle cx="${x}" cy="${y}" r="${radius}" class="ev-point ${css}" data-pick="${escape(id)}"${interaction}><title>${escape(title)}</title></circle>`;
  }

  function ring(x, y, radius) {
    return `<circle cx="${x}" cy="${y}" r="${radius + 2.5}" class="ev-ring"/>`;
  }

  function band(f, x1, x2) {
    return `<rect x="${x1}" y="${f.top}" width="${x2 - x1}" height="${f.bottom - f.top}" class="ev-selected-band"/>`;
  }

  function wirePoints(handler) {
    plot.querySelectorAll('[data-pick]').forEach(point => {
      point.onclick = () => handler(point.dataset.pick);
      point.onkeydown = event => {
        if (event.key !== 'Enter' && event.key !== ' ') return;
        event.preventDefault();
        const id = point.dataset.pick;
        handler(id);
        plot.querySelector(`[data-pick="${CSS.escape(id)}"][tabindex]`)?.focus({preventScroll: true});
      };
    });
  }

  function cases() {
    const backtest = context.scenario === 'S2' && context.includeGdp
      ? data.s2BacktestWithGdp : data.backtests[context.scenario];
    return backtest?.[context.outcome + '|' + context.horizon] || [];
  }

  function earlierFalls(count) {
    return count + (count === 1 ? ' earlier fall' : ' earlier falls');
  }

  function historySpec() {
    const {scenario, settings: s} = context;
    if (scenario === 'S1') {
      return {
        title: 'What happened after past government falls?',
        note: 'Survey changes are measured from the last pre-fall wave. The plot includes cases with a recorded wait from the fall to the next full cabinet.',
        setting: s.days_no_gov, units: ' days', settingDetail: `${earlierFalls(s.cabinet_falls_24m)} · ${s.early_election ? 'early election' : 'no early election'}`,
        x: episode => episode.days, xTitle: 'Days until the next full cabinet',
        domain: [-28, 800], ticks: [0, 150, 300, 450, 600, 750],
        match: episode => Math.abs(episode.days - s.days_no_gov) <= 30
          && Math.abs(episode.earlier - s.cabinet_falls_24m) <= 1 && episode.early === !!s.early_election,
        proximity: episode => Math.abs(episode.days - s.days_no_gov) / 30
          + Math.abs(episode.earlier - s.cabinet_falls_24m) + (episode.early === !!s.early_election ? 0 : 1),
        matchLabel: 'within 30 days and 1 prior fall, same election status',
        radius: episode => 4 + episode.earlier, sizeLabel: 'Larger dots mean more earlier falls',
        detail: episode => `${episode.days} days · ${earlierFalls(episode.earlier)} · ${episode.early ? 'early election' : 'no early election'}`,
      };
    }
    if (scenario === 'S2') {
      const hasGdp = context.includeGdp;
      const showGdp = hasGdp && context.s2Axis === 'gdp_fall';
      const unemploymentGap = episode => Math.abs(episode.rise - s.unemp_pp);
      const gdpGap = episode => hasGdp ? Math.abs(episode.gdpFall - s.gdp_fall) : 0;
      return {
        title: 'How did countries fare in the financial crisis?',
        note: 'Each dot is one country in the same crisis. Survey changes are measured from the 2006–07 average. Peak unemployment and the GDP low can occur after the selected survey.',
        setting: showGdp ? s.gdp_fall : s.unemp_pp, units: showGdp ? '%' : ' pp',
        settingDetail: showGdp ? `selected GDP fall · unemployment +${s.unemp_pp} pp`
          : hasGdp ? `selected unemployment rise · GDP fall ${s.gdp_fall}%` : 'selected unemployment rise',
        x: episode => showGdp ? episode.gdpFall : episode.rise,
        xTitle: showGdp ? 'Real GDP fall from 2007 (%)' : 'Unemployment change to peak (pp)',
        domain: showGdp ? [-1, 29] : [-1.5, 21],
        ticks: showGdp ? [0, 5, 10, 15, 20, 25] : [0, 5, 10, 15, 20],
        match: episode => unemploymentGap(episode) <= 2 && gdpGap(episode) <= 3,
        proximity: episode => unemploymentGap(episode) / 2 + gdpGap(episode) / 3,
        matchLabel: hasGdp ? 'within 2 pp of unemployment rise and 3 points of GDP fall' : 'within 2 points of your setting',
        radius: () => 5, sizeLabel: 'One dot per country',
        detail: episode => `unemployment ${signed(episode.rise)} pp · GDP fall ${rounded(episode.gdpFall)}% · unemployment peak ${monthLabel(episode.peak)}`,
      };
    }
    return {
      title: 'What happened in past energy shocks?',
      note: 'Energy inflation is the average over the completed surge. Survey changes are measured from the pre-shock baseline using the two prior surveys.',
      setting: s.energy_yoy, units: '%', settingDetail: s.duration_m + '-month setting',
      x: episode => episode.rise, xTitle: 'Average energy inflation (% year on year)',
      domain: [10, 67], ticks: [20, 30, 40, 50, 60], displayTick: n => n + '%',
      match: episode => Math.abs(episode.rise - s.energy_yoy) <= 5 && Math.abs(episode.months - s.duration_m) <= 3,
      proximity: episode => Math.abs(episode.rise - s.energy_yoy) / 5 + Math.abs(episode.months - s.duration_m) / 3,
      matchLabel: 'within 5 points and 3 months',
      radius: episode => 3 + Math.sqrt(episode.months), sizeLabel: 'Larger dots mean longer surges',
      detail: episode => `${episode.rise}% for ${episode.months} months`,
    };
  }

  function history() {
    const spec = historySpec();
    const rows = cases().map(row => ({...row, episode: episodes.get(row.id)}))
      .filter(row => Number.isFinite(spec.x(row.episode)));
    const close = row => spec.match(row.episode);
    layoutSubheading(spec.title, `${context.outcomeLabel} · ${context.horizonLabel}`, spec.note);
    if (!rows.length) return empty('No historical cases are available for this survey and follow-up.');
    const similar = rows.filter(close).length;
    setMetrics([[spec.setting + spec.units, spec.settingDetail], [similar + ' / ' + rows.length, spec.matchLabel]]);
    const proximity = row => spec.proximity(row.episode);
    const chosen = rows.find(row => row.id === active.history) || rows.slice().sort((a, b) => proximity(a) - proximity(b))[0];
    setOptions(context.scenario === 'S2' ? 'Inspect a country' : 'Inspect a past episode',
      episodeOptions(rows.map(row => row.episode)), chosen.id);
    const y = extent(rows.map(row => row.observed));
    const values = rows.map(row => spec.x(row.episode));
    const f = frame(Math.min(spec.domain[0], ...values), Math.max(spec.domain[1], ...values), -y.bound, y.bound);
    const xTicks = spec.ticks.map(n => [n, spec.displayTick ? spec.displayTick(n) : integer(n)]);
    const describe = row => {
      const name = countryName(row.country);
      const timing = context.scenario === 'S2' ? '' : ' · ' + episodeLabel(row.episode);
      return `${name}${timing} · ${spec.detail(row.episode)} · observed change ${signed(row.observed)} pp`;
    };
    const marks = rows.slice().sort((a, b) => Number(close(a)) - Number(close(b))).map(row => {
      const x = f.x(spec.x(row.episode));
      const pos = f.y(row.observed);
      const radius = spec.radius(row.episode);
      return dot(x, pos, radius, row.id, describe(row), close(row) ? 'ev-near' : '')
        + (row.id === chosen.id ? ring(x, pos, radius) : '');
    }).join('');
    plot.innerHTML = svg(f, 'Observed survey changes by historical shock severity',
      axes(f, y.ticks, xTicks, 'Observed change (pp)', spec.xTitle)
      + line(f.x(spec.setting), f.top, f.x(spec.setting), f.bottom, 'ev-dashed') + marks);
    setLegend([['point', spec.sizeLabel], ['near', 'Dark dots match the limits above'], ['guide', 'Selected setting']]);
    setReadout(`${describe(chosen)} on ${dateLabel(chosen.surveyDate)}`);
    wirePoints(id => { active.history = id; history(); });
  }

  function whisker(x, low, high, css, cap) {
    return line(x, low, x, high, css) + line(x - cap, low, x + cap, low, css)
      + line(x - cap, high, x + cap, high, css);
  }

  function estimates() {
    const rows = context.estimates.filter(row => !row.na);
    const isEnergy = context.scenario === 'E';
    let comparison = 'Each dot compares one follow-up survey with the pre-shock baseline.';
    if (isEnergy) {
      comparison = 'Each dot compares a survey after the shock starts with the average of the two pre-shock surveys.';
    }
    if (context.scenario === 'S2') {
      comparison = context.includeGdp
        ? 'Each dot shows the estimated change relative to a country with zero GDP fall and zero unemployment rise.'
        : 'Each dot shows the estimated change relative to a country with zero unemployment rise.';
    }
    layoutSubheading('Estimates at each survey', context.outcomeLabel,
      comparison + ' The single-case range uses the errors from historical back-tests.');
    if (!rows.length) return empty('No estimates are available for this outcome.');
    const y = extent(rows.flatMap(row => [row.lo, row.hi, row.c - (row.single || 0), row.c + (row.single || 0)]));
    const f = frame(0.45, rows.at(-1).h + 0.55, -y.bound, y.bound);
    const short = row => width < 430 && context.scenario === 'S1' ? 'Wave ' + row.h : row.label;
    const marks = rows.map(row => {
      const x = f.x(row.h);
      const outer = row.single == null ? '' : whisker(x, f.y(row.c - row.single), f.y(row.c + row.single), 'ev-case-range', 5);
      const detail = `${row.label} · estimate ${signed(row.c)} pp · average range ${signed(row.lo)} to ${signed(row.hi)} pp`;
      return outer + whisker(x, f.y(row.lo), f.y(row.hi), 'ev-range', 9)
        + dot(x, f.y(row.c), 5, row.h, detail, 'ev-point-selected', true);
    }).join('');
    const current = rows.find(row => row.h === context.horizon);
    const highlight = current ? band(f, f.x(current.h) - 15, f.x(current.h) + 15) : '';
    plot.innerHTML = svg(f, `${context.outcomeLabel} estimates and uncertainty by follow-up survey`,
      highlight + axes(f, y.ticks, rows.map(row => [row.h, short(row)]), 'Estimated change (pp)', 'Follow-up after shock onset') + marks);
    setLegend([['point', 'Estimate'], ['line', isEnergy ? 'Range for the average across model shapes' : '90% range for the average'], ['outer', 'Single-case range from past errors']]);
    if (current) {
      const range = current.single == null ? '' : ` · single case ${signed(current.c - current.single)} to ${signed(current.c + current.single)} pp`;
      setReadout(`${current.label} · estimate ${signed(current.c)} pp · average range ${signed(current.lo)} to ${signed(current.hi)} pp${range}`);
    }
    wirePoints(id => {
      $('horizon').value = id;
      $('horizon').dispatchEvent(new Event('change'));
    });
  }

  function backtest() {
    const rows = cases();
    const isCrisis = context.scenario === 'S2';
    layoutSubheading('How close were estimates for held-out cases?',
      `${context.outcomeLabel} · ${context.horizonLabel}`,
      'Observed values use the adjustments in the original study. A point on the diagonal means the estimate matched the observed change.');
    if (!rows.length) return empty('No back-test is available for this outcome and follow-up.');
    const mean = values => values.reduce((sum, value) => sum + value, 0) / values.length;
    const modelError = mean(rows.map(row => Math.abs(row.actual - row.predicted)));
    const zeroError = mean(rows.map(row => Math.abs(row.actual)));
    setMetrics([[rounded(modelError) + ' pp', 'average model miss'], [rounded(zeroError) + ' pp', 'average miss guessing no change'],
      [rows.length, isCrisis ? 'countries in one crisis' : 'held-out episodes']]);
    const selected = rows.find(row => row.id === active.backtest) || rows.find(row => row.country === 'FRA') || rows[0];
    function caseLabel(row) {
      const episode = episodes.get(row.id);
      const date = episode && !isCrisis ? episodeLabel(episode) : '';
      return countryName(row.country) + (date ? ' · ' + date : '');
    }
    setOptions('Inspect a held-out case', rows.slice().sort((a, b) => caseLabel(a).localeCompare(caseLabel(b)))
      .map(row => ({id: row.id, label: caseLabel(row)})), selected.id);
    const y = extent(rows.flatMap(row => [row.predicted, row.actual]));
    const f = frame(-y.bound, y.bound, -y.bound, y.bound);
    const marks = rows.map(row => {
      const x = f.x(row.predicted);
      const pos = f.y(row.actual);
      const title = `${caseLabel(row)} · estimated ${signed(row.predicted)} · observed ${signed(row.actual)} pp`;
      return dot(x, pos, 4.5, row.id, title, row.id === selected.id ? 'ev-point-selected' : '')
        + (row.id === selected.id ? ring(x, pos, 4.5) : '');
    }).join('');
    const grid = axes(f, y.ticks, y.ticks.filter((_, i) => width > 480 || i % 2 === 0)
      .map(n => [n, integer(n)]), 'Observed change (pp)', 'Estimated change (pp)');
    plot.innerHTML = svg(f, 'Estimated and observed changes in historical cases left out of model fitting',
      grid + line(f.left, f.bottom, f.right, f.top, 'ev-dashed') + marks);
    setLegend([['point', isCrisis ? 'One country' : 'One past episode'], ['guide', 'Estimate equals observed change']]);
    setReadout(`${caseLabel(selected)} · estimated ${signed(selected.predicted)} pp · observed ${signed(selected.actual)} pp · miss ${rounded(Math.abs(selected.actual - selected.predicted))} pp`);
    wirePoints(id => { active.backtest = id; backtest(); });
  }

  const views = {history, waves: estimates, backtest};

  function render() {
    if (!context) return;
    tabs.forEach(tab => {
      const selected = tab.dataset.view === view;
      tab.setAttribute('aria-selected', selected);
      tab.tabIndex = selected ? 0 : -1;
      if (selected) $('ev-panel').setAttribute('aria-labelledby', tab.id);
    });
    $('ev-context').textContent = `${context.scenarioName} · ${context.outcomeLabel}`;
    width = Math.max(218, Math.round(plot.getBoundingClientRect().width));
    setOptions('', [], '');
    setMetrics([]);
    setLegend([]);
    setReadout('');
    views[view]();
  }

  function activate(next) {
    view = next;
    render();
  }

  tabs.forEach((tab, index) => {
    tab.onclick = () => activate(tab.dataset.view);
    tab.onkeydown = event => {
      const moves = {ArrowRight: (index + 1) % tabs.length, ArrowLeft: (index + tabs.length - 1) % tabs.length, Home: 0, End: tabs.length - 1};
      if (!(event.key in moves)) return;
      event.preventDefault();
      const target = tabs[moves[event.key]];
      activate(target.dataset.view);
      target.focus();
    };
  });
  select.onchange = () => {
    active[view] = select.value;
    render();
  };
  new ResizeObserver(() => {
    if (Math.max(218, Math.round(plot.getBoundingClientRect().width)) !== width) render();
  }).observe(plot);

  window.ScenarioEvidence = {
    update(next) {
      context = next;
      active = selections[context.scenario];
      section.hidden = false;
      $('evidence-jump').hidden = false;
      render();
    },
  };
})();
