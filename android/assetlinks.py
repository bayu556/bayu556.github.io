import json, sys
p = '.well-known/assetlinks.json'
pkg = 'io.github.bayu556.bercerita'
data = [e for e in json.load(open(p)) if e['target'].get('package_name') != pkg]
data.append({'relation': ['delegate_permission/common.handle_all_urls'],
             'target': {'namespace': 'android_app', 'package_name': pkg, 'sha256_cert_fingerprints': [sys.argv[1]]}})
json.dump(data, open(p, 'w'), indent=2)
