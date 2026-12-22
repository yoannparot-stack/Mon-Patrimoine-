# Keep the accepted presentation assets identical to the reviewed previews.
import hashlib,pathlib
expected={
 'visual-refresh.js':'522010b9bec4d25e02117d58cf3d614232fb559b16a2dab16bf916632c0097cb',
 'client-simplicity.js':'d5f1dae4fb4e5bd92341494f6fdd83b01d7b414dcf572940c37b0ededc7ba4bf',
}
for name,digest in expected.items():
 assert hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest()==digest,name+' differs from accepted previews'
print('PASS accepted preview source hashes')
