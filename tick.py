"""Keeps the counters of LOFF going. GitHub runs it once a day (.github/workflows/count.yml).

1. Makes the files LOFF downloads to be counted, for the days ahead.
2. Writes to downloads.csv how often LOFF's releases were downloaded: GitHub tells only the total, not the days.

    python tick.py          needs GITHUB_TOKEN with the right to write to the repository
    python tick.py --look   only says what it would do
"""
import csv
import datetime as dt
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request

APP = 'Lernoff/loff-tablet'
HERE = os.environ.get('GITHUB_REPOSITORY', 'Lernoff/loff-count')
AHEAD = 45
LOOK = '--look' in sys.argv
FILE = pathlib.Path(__file__).resolve().parent / 'downloads.csv'


def call(url, body=None, kind='application/json'):
    head = {'Accept': 'application/vnd.github+json', 'User-Agent': 'loff-count'}
    if os.environ.get('GITHUB_TOKEN'):
        head['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
    if body is not None:
        head['Content-Type'] = kind
    with urllib.request.urlopen(urllib.request.Request(url, body, head), timeout=60) as r:
        return json.load(r)


def pages(url):
    n = 1
    while True:
        part = call(f'{url}?per_page=100&page={n}')
        yield from part
        if len(part) < 100:
            return
        n += 1


def names(first, days):
    """Every counter of these days, in the order LOFF names them (native/src/count.rs)."""
    out = {}
    for i in range(days):
        d = first + dt.timedelta(i)
        year, week, _ = d.isocalendar()
        for name in (f'day-{d}', f'week-{year}-{week:02}', f'steady-{year}-{week:02}', f'month-{d:%Y-%m}', f'new-{d:%Y-%m}'):
            out[name] = name.split('-')[1]
    return out


def make_counters(today):
    api = f'https://api.github.com/repos/{HERE}/releases'
    wanted = names(today - dt.timedelta(1), AHEAD + 1)
    for year in sorted(set(wanted.values())):
        try:
            release = call(f'{api}/tags/{year}')
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            release = None
        have = {a['name'] for a in pages(f'{api}/{release["id"]}/assets')} if release else set()
        missing = [n for n, y in wanted.items() if y == year and n not in have]
        print(f'{year}: {len(have)} counters, {len(missing)} to make')
        if LOOK or not missing:
            continue
        if not release:
            release = call(api, json.dumps({'tag_name': year, 'name': f'Counters {year}', 'body': 'See the README.'}).encode())
        upload = release['upload_url'].split('{')[0]
        for name in missing:
            call(f'{upload}?name={name}', b'1\n', 'application/octet-stream')
            time.sleep(0.8)  # (GitHub asks for no more than 80 a minute.)


def note(rows, day, now):
    """The rows with the totals of `day`: only what changed since the row before."""
    rows = [r for r in rows if r[0] < day]
    last = {(r[1], r[2]): int(r[3]) for r in rows}
    return rows + [[day, tag, name, str(n)] for (tag, name), n in sorted(now.items()) if last.get((tag, name)) != n]


def write_downloads(now):
    # Just after midnight the totals are those of the day that ended.
    day = str((now - dt.timedelta(hours=12)).date())
    totals = {(r['tag_name'], a['name']): a['download_count']
              for r in pages(f'https://api.github.com/repos/{APP}/releases') for a in r['assets']}
    rows = list(csv.reader(FILE.open(encoding='utf-8')))[1:] if FILE.exists() else []
    rows = note(rows, day, totals)
    print(f'{day}: {sum(totals.values())} downloads of {len(totals)} files, {len(rows)} rows')
    if not LOOK:
        with FILE.open('w', encoding='utf-8', newline='\n') as f:
            csv.writer(f, lineterminator='\n').writerows([['date', 'release', 'file', 'total'], *rows])
        (FILE.parent / 'checked.txt').write_text(f'{now:%Y-%m-%d %H:%M} UTC\n', encoding='utf-8')


if __name__ == '__main__':
    utc = dt.datetime.now(dt.timezone.utc)
    write_downloads(utc)
    make_counters(utc.date())
