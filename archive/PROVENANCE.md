# Provenance

- Source: US Naval Observatory, Astronomical Applications Department, Earth's Seasons and Apsides API (version 4.0.1), `https://aa.usno.navy.mil/api/seasons?year=YYYY`, documented at https://aa.usno.navy.mil/data/api
- Retrieved: 23 December 2026, one request per year from 1700 to 2100 (the full range the service offers), no time zone or daylight saving option set (so Universal Time).
- File: `usno-seasons.jsonl`, one API response per line in year order, whitespace removed and keys sorted, values untouched.
- sha256: `1b87dacd441f1c0b2c019be9924e1da40c5b00d8af58088090fdb5358aad4666`
- robots.txt: none (https://aa.usno.navy.mil/robots.txt returns 404 on 23 December 2026).
- Terms, from the site's Privacy and Security Notice (https://aa.usno.navy.mil/about/PrivacyNotice): "All information on this site is considered public information and may be distributed or copied unless otherwise specified. Use of appropriate byline/photo/image credits is requested." As a US federal government work it has no copyright in the United States (17 U.S.C. 105, https://www.law.cornell.edu/uscode/text/17/105).

## Cross-checks, 23 December 2026

- March equinox, all 401 years, against P. Rocher, "Équinoxe de printemps entre 1583 et 2999", IMCCE, Paris Observatory (https://www.imcce.fr/newsletter/docs/Equinoxe_printemps_1583_2999.pdf): same date every year, times within 2 minutes.
- All four events, 2001 to 2100, against Fred Espenak's tables (https://www.astropixels.com/ephemeris/soleq2001.html): within 2 minutes up to 2075, within 4 minutes after that (largest gap in 2098).
- Perihelion and aphelion, 2001 to 2100, against https://www.astropixels.com/ephemeris/perap2001.html: within 1 minute.
