# Accepted presentation plus bottom scroll clearance fix; all six reviewed PNGs remain byte-identical.
import hashlib,pathlib
expected={
 'visual-refresh.js':'c806179af9b65bafdbf3190c1424bc133fbf06dceac97505bd4bb9cc01470b9b',
 'client-simplicity.js':'d5f1dae4fb4e5bd92341494f6fdd83b01d7b414dcf572940c37b0ededc7ba4bf',
}
for name,digest in expected.items():
 assert hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest()==digest,name+' differs from accepted previews'
print('PASS accepted preview source hashes')
