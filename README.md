# 52 Affirmations · 52 உறுதிமொழிகள் — The Affirmation

A simple, offline reading app: one affirmation for each week of the year, in English and Tamil, with its poster and the meaning of the week.

- Home: the 52 weeks. Week page: poster, affirmation (English and Tamil, line by line), meaning, previous / next.
- Settings: language (EN / த / both), text size, light or dark. Nothing else.
- Works offline once opened; can be installed on a phone.

## Credit
An unofficial, non-commercial study companion to *52 Weekly Affirmations* by Joseph Murphy (© JMW Group). The meanings are summaries in our own words.

## Run locally
```
python -m http.server 8000
```
then open http://localhost:8000

## Test before publishing
```
python tests/run.py
```
About 130 checks: every week in English, Tamil and both, light and dark, phone and tablet widths, posters, controls.

## Change content
Edit `content.js`, bump `VERSION` in `sw.js`, run the tests.
