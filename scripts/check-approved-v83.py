# Reviewed presentation plus pending dashboard clearance correction; source integrity for the next authorized build.
import hashlib,pathlib
expected={
 'visual-refresh.js':'3a5125bc6876c4d07790a27699671253b0537a5959c7a9bdec756166b55f631b',
 'client-simplicity.js':'d5f1dae4fb4e5bd92341494f6fdd83b01d7b414dcf572940c37b0ededc7ba4bf',
}
for name,digest in expected.items():
 assert hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest()==digest,name+' differs from accepted previews'
print('PASS accepted preview source hashes')
