# gen — the codebox held to ltc.js without Max

`genexpr.mjs` runs a gen~ codebox in Node (a translator for the GenExpr subset GoButton's two codeboxes
use); `check-gen.mjs` holds both codeboxes to ltc.js sample for sample (44 claims); `gen-reader.mjs` is
the reader codebox as a gauntlet reader. The record and what it does and does not say: `../README.md`
§ The gen~ copy, held without Max. Not an entry.

    node check-gen.mjs
    node ../../hostile/gauntlet.mjs run ../build/gen/gen-reader.mjs     (from hostile/)
