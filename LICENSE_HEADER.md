# Starisian Technologies License Headers

All Starisian Technologies code is **proprietary**. [`LICENSE.md`](LICENSE.md)
is the only license. Every source file states that in one of the headers
below. No other license, open source or source-available, applies to any
file. No file may carry another license's header or identifier, including an
`SPDX-License-Identifier` line or Business Source License fields.

The headers below are the only approved wording. Each one appears in every
comment syntax the template covers. Change only the comment delimiters, never
the text.

---

## Full License Header

Use in all primary source files (e.g., main modules, core libraries, dataset processors).

### Full, `/* */`: JavaScript, TypeScript, PHP

```text
/************************************************************************
 * STARISIAN TECHNOLOGIES PROPRIETARY AND CONFIDENTIAL
 * __________________
 *
 * Copyright © 2026 Starisian Technologies (Max Barrett)
 * All Rights Reserved.
 *
 * NOTICE: All information, technical concepts, and intellectual property
 * contained herein are, and remain the property of Starisian Technologies.
 * This material is protected by trade secret, copyright, and patent law.
 *
 * Access to this software is granted strictly under the terms of a
 * Starisian Technologies Service Agreement, Commercial License, or
 * Employment Agreement. Dissemination, reproduction, or reverse
 * engineering of this material is strictly forbidden unless prior
 * written permission is obtained from Starisian Technologies.
 ************************************************************************/
```

### Full, `#`: Python, shell

```text
# ************************************************************************
# STARISIAN TECHNOLOGIES PROPRIETARY AND CONFIDENTIAL
# __________________
#
# Copyright © 2026 Starisian Technologies (Max Barrett)
# All Rights Reserved.
#
# NOTICE: All information, technical concepts, and intellectual property
# contained herein are, and remain the property of Starisian Technologies.
# This material is protected by trade secret, copyright, and patent law.
#
# Access to this software is granted strictly under the terms of a
# Starisian Technologies Service Agreement, Commercial License, or
# Employment Agreement. Dissemination, reproduction, or reverse
# engineering of this material is strictly forbidden unless prior
# written permission is obtained from Starisian Technologies.
# ************************************************************************
```

### Full, `<!-- -->`: HTML

```text
<!--
************************************************************************
STARISIAN TECHNOLOGIES PROPRIETARY AND CONFIDENTIAL
__________________

Copyright © 2026 Starisian Technologies (Max Barrett)
All Rights Reserved.

NOTICE: All information, technical concepts, and intellectual property
contained herein are, and remain the property of Starisian Technologies.
This material is protected by trade secret, copyright, and patent law.

Access to this software is granted strictly under the terms of a
Starisian Technologies Service Agreement, Commercial License, or
Employment Agreement. Dissemination, reproduction, or reverse
engineering of this material is strictly forbidden unless prior
written permission is obtained from Starisian Technologies.
************************************************************************
-->
```

---

## Short License Header

Use in secondary or supporting files (e.g., utility helpers, config files, templates).

### Short, `/* */`: JavaScript, TypeScript, PHP

```text
/************************************************************************
 * STARISIAN TECHNOLOGIES - PROPRIETARY AND CONFIDENTIAL
 * Copyright © 2026 Starisian Technologies (Max Barrett)
 * PATENT PENDING — Inventors: Max Barrett (@MaximillianGroup), Obafa (@Obafa, select applications)
 * Jurisdiction: Los Angeles, CA
 ************************************************************************/
```

### Short, `#`: Python, shell

```text
# ************************************************************************
# STARISIAN TECHNOLOGIES - PROPRIETARY AND CONFIDENTIAL
# Copyright © 2026 Starisian Technologies (Max Barrett)
# PATENT PENDING — Inventors: Max Barrett (@MaximillianGroup), Obafa (@Obafa, select applications)
# Jurisdiction: Los Angeles, CA
# ************************************************************************
```

### Short, `<!-- -->`: HTML

```text
<!--
************************************************************************
STARISIAN TECHNOLOGIES - PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 Starisian Technologies (Max Barrett)
PATENT PENDING — Inventors: Max Barrett (@MaximillianGroup), Obafa (@Obafa, select applications)
Jurisdiction: Los Angeles, CA
************************************************************************
-->
```

---

## Placement

- The header comes before any other content: imports, docstrings,
  directives and `"use strict"`.
- A shebang (`#!`) stays on line 1, and the header follows it.
- In PHP, the header follows the opening `<?php` line.
- In Python, the header comes before the module docstring.
- `__init__.py` files are exempt. They may be empty or contain only package
  declarations.

## Enforcement

The CI job `license-headers` (`.github/workflows/license-headers.yml`) runs
`python3 .github/scripts/check-license-headers.py`. It fails when either of the
following is true.

- A source file does not open with a header above. Source files are `.js`,
  `.mjs`, `.cjs`, `.jsx`, `.ts`, `.tsx`, `.php`, `.py`, `.sh` and `.html`.
  The check looks for **both** marker lines, which every header above
  contains, within the first 25 lines:
  - `Copyright © <year> Starisian Technologies (Max Barrett)`
  - `STARISIAN TECHNOLOGIES PROPRIETARY AND CONFIDENTIAL`, or the Short
    header's `STARISIAN TECHNOLOGIES - PROPRIETARY AND CONFIDENTIAL`
- Any tracked file carries a marker of another license:
  `SPDX-License-Identifier`, the Business Source License name or its
  `Change License:` field, or the retired `Copyright (c) Starisian Technologies`
  form. Only `LICENSE.md` and this file are exempt.

Third-party, vendored and generated trees (`vendor/`, `node_modules/`, `dist/`,
`build/`) keep their upstream notices and are not scanned. Files that cannot
hold comments, such as JSON, are covered by `LICENSE.md` alone. The scan for
other licenses' markers still applies to them.

Run the same check locally before opening a pull request:

```bash
python3 .github/scripts/check-license-headers.py
```

*© 2026 Starisian Technologies (Max Barrett). All Rights Reserved. Patent Pending.*
