#!/usr/bin/env python3
"""Generate README.md from samsara-fedramp-certification-package-overview.json.

    python3 scripts/render_readme.py            write README.md from the JSON file
    python3 scripts/render_readme.py --check    exit 1 if README.md is not what the JSON file gives

The JSON file is the single source. It is generated from Samsara's FedRAMP Certification Package
Overview by the package release scripts and is not edited by hand. README.md is not edited by hand
either: change the JSON through a package release, run this script, and commit both files.
A check on every pull request runs this script with --check (FedRAMP rule CDS-CSO-CBF).
Standard library only.
"""
import json
import os
import sys

JSON_NAME = 'samsara-fedramp-certification-package-overview.json'
# Public address of the JSON file. jsDelivr serves the main branch of this repository with the headers FedRAMP
# requires (Content-Type application/json, X-Content-Type-Options: nosniff, cross-origin reads allowed).
PUBLIC_URL = 'https://cdn.jsdelivr.net/gh/samsarahq/samsara-fr-info@main/' + JSON_NAME
STATUS = 'certification in progress'      # change when FedRAMP grants the certification


def need(d, *path):
    cur = d
    for key in path:
        if not isinstance(cur, dict) or cur.get(key) in (None, '', []):
            raise SystemExit('ERROR: %s is missing or empty in %s' % ('.'.join(path), JSON_NAME))
        cur = cur[key]
    return cur


def cell(text):
    return str(text).replace('|', '\\|').replace('\n', ' ').strip()


def sentence(text):
    text = str(text).strip()
    return text if text.endswith('.') else text + '.'


def render(d):
    ident, props = need(d, 'serviceIdentification'), need(d, 'serviceProperties')
    meta = need(d, 'certificationPackageMetadata')
    name = '%s (%s)' % (need(ident, 'serviceName'), need(ident, 'serviceAcronym'))
    path = 'FedRAMP %s, Class %s, %s path' % (need(ident, 'certificationType'), need(ident, 'certificationClass'), need(ident, 'certificationPath'))
    assessor = (d.get('assessor') or {}).get('assessorName') or 'None (Class A does not require an independent assessment)'
    logo = need(ident, 'logo').rsplit('/', 1)[-1]
    rows = [
        ('Provider', need(ident, 'providerName')),
        ('Service', name),
        ('FedRAMP ID', need(ident, 'fedRampPackageId')),
        ('Certification path', '%s — %s' % (path, STATUS)),
        ('Service model', ', '.join(need(props, 'serviceType'))),
        ('Deployment model', need(props, 'deploymentModel')),
        ('Business categories', ', '.join(need(props, 'businessCategory'))),
        ('UEI', need(ident, 'ueiNumber')),
        ('Next ongoing certification report date', need(props, 'nextOngoingCertificationReportDate')),
        ('FedRAMP Recognized independent assessment service', assessor),
        ('Logo', '[%s](./%s)' % (logo, logo)),
    ]
    out = [
        '# Samsara — FedRAMP public information',
        '',
        "This repository hosts Samsara's public FedRAMP information for the **%s** in both machine-readable and human-readable formats, "
        'as required by the FedRAMP Consolidated Rules for 2026 (CDS-CSO-PUB, Public Information).' % name,
        '',
        '**Machine-readable file:** [`%s`](./%s)' % (JSON_NAME, JSON_NAME),
        'Conforms to the [FedRAMP Certification Package Overview schema](%s). Served as JSON at `%s`' % (need(d, '$schema'), PUBLIC_URL),
        '',
        'Version %s, last updated %s. This page is generated from the JSON file by `scripts/render_readme.py`; neither file is edited by hand.'
        % (need(meta, 'version'), need(meta, 'lastUpdated')[:10]),
        '',
        '## Cloud service offering',
        '',
        '| | |',
        '|---|---|',
    ]
    out += ['| %s | %s |' % (k, cell(v)) for k, v in rows]
    out += ['', '## Service description', '', need(ident, 'serviceDescription'), '',
            '## Services included', '', '| Service | Security category | Available since |', '|---|---|---|']
    for s in need(d, 'certifiedServices'):
        out.append('| %s — %s | %s | %s |' % (cell(need(s, 'serviceName')), cell(need(s, 'serviceDescription')).rstrip('.'),
                                              cell(s.get('securityCategory', '')), cell(s.get('dateAvailable', ''))))
    if d.get('notIncluded'):
        out += ['', 'Not included in the FedRAMP scope: %s' % sentence(d['notIncluded'])]
    out += ['', '## Contacts', '', '| Role | Contact |', '|---|---|']
    for c in need(d, 'contactInformation'):
        out.append('| %s | %s — %s |' % (cell(need(c, 'contactType')), cell(need(c, 'contactName')), cell(need(c, 'contactEmail'))))
    tc, scg = need(props, 'trustCenter'), need(props, 'secureConfigurationGuidance')
    out += [
        '', '## Documentation and trust center', '',
        'Samsara provides %s' % sentence(need(d, 'documentationOverview')), '',
        '- **Trust center:** %s — %s' % (need(tc, 'url'), sentence(need(tc, 'accessRequestInstructions'))),
        '- **Secure configuration guidance:** %s' % need(scg, 'repositoryDescription'),
        '- **Product website:** %s' % need(ident, 'website'),
        '', '## Maintenance', '',
        'This information is reviewed and updated by the Samsara Security GRC team at least quarterly, and after any change that affects its accuracy. '
        'Questions: %s.' % next(c['contactEmail'] for c in d['contactInformation'] if c['contactType'] == 'Security'),
        '',
    ]
    return '\n'.join(out)


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(root, JSON_NAME), encoding='utf-8') as f:
        want = render(json.load(f))
    readme = os.path.join(root, 'README.md')
    if '--check' in sys.argv[1:]:
        with open(readme, encoding='utf-8') as f:
            have = f.read()
        if have != want:
            print('README.md does not match %s. Run: python3 scripts/render_readme.py' % JSON_NAME)
            sys.exit(1)
        print('README.md matches %s' % JSON_NAME)
    else:
        with open(readme, 'w', encoding='utf-8') as f:
            f.write(want)
        print('README.md written from %s' % JSON_NAME)


if __name__ == '__main__':
    main()
