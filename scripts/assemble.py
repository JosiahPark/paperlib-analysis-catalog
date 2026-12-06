# SPDX-License-Identifier: MIT
import sys
tpl, meta, out = sys.argv[1:4]
t = open(tpl, encoding='utf-8').read()
m = open(meta, encoding='utf-8').read().replace('</', '<\\/')
assert '/*__META__*/' in t
open(out, 'w', encoding='utf-8').write(t.replace('/*__META__*/', m))
print('index.html bytes', len(t) + len(m))
