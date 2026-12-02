# Changelog

Every release has its section here, written at release time from the
changes since the previous one and published as the GitHub release notes.

## 1.4.0 — 2026-12-02

### Added

- Owner and responsible pickers offer the organisation's functions above the people, and store a reference that follows a renamed person or function (shared)
- Without Pilot, the module keeps its own functions, managed in its settings (shared)
- Measure responsibles and evidence owners reference the directory
- Keep Pilot's accounts and match review accounts by login on the perimeter
- Accounts from Pilot are read-only and rule their perimeter
- A user's status and contract type in Pilot's words (export schema rev 2)
- Status and contract type in the Users tab
- A user's status and contract type are two notions
- Follow Pilot's directory from the Users tab
- A project's users can follow Pilot's directory
- A Users tab, with the accounts of each user
- GH-04 matches the members to the accounts of the project's users
- The users of a project and their accounts per perimeter, entered or imported
- GH-03 judges two-factor authentication person by person
- Each collection gives the state of every resource and a JSON record
- A collector needing a directory of the people is not activated
- Show what a connection test read, open a monitoring's history in a window
- A repository the plan cannot protect is a GitHub finding
- Read a GitHub organisation live, with a read-only token
- A failed STS fallback names both regions asked
- Run a monitoring again from the monitoring panel
- Live AWS connections on screen, with the role template
- Read AWS live through an assumed read-only role
- Edit a connection, and say which requirement a proposal serves
- The automated monitoring on screen — measure window, panel, collected proofs
- List a project's monitorings
- Deleting a monitored measure stops its monitoring
- The coverage of a framework, and suggestions the project confirms or rejects
- The status and Pilot's posture read the collected proofs
- The daily monitoring loop, the tiered purge and the alert after two days of errors
- Exclusions of monitoring findings, temporary ones through the derogation register
- The history of a collected proof, its raw data, and a monitoring's settings
- Activate the monitoring of a measure, and lock what it owns
- Monitors, collected versions and exclusions, and one collection end to end
- The GitHub collector rules over MedSecure's demonstration data
- The AWS collector rules over MedSecure's demonstration data
- Connection routes and the simulated provider's connection test
- Project-scoped connections with encrypted secrets
- Name the not-assessable status on screen
- Collected proof validity and the unassessable status
- Derive a collection result from the source data and the exclusions
- Choose the collected versions a tiered retention keeps
- Ship the AWS and GitHub collector catalog and its loader
- Every proof has a source, kept by the server (export schema rev 2)
- The screen shows the status the server computed
- Compute the compliance status on the server, for the screen and the posture
- A bulk selection can stand for more items than its keys, with a change callback (shared)
- Finding view target can link to a page (shared)
- Typed date field and calendar for every date input (frontend)

### Fixed

- People who left keep their name where they own something; a notification run waits while Pilot cannot be read; switching the directory source carries the references over and is refused while Pilot cannot be read (shared)
- Framework mappings name the requirements their frameworks ship
- Drop the users' account state and last login, export schema rev 4
- A modal window takes the size it asks for (shared)
- One finding per resource, and a two-factor filter GitHub ignored is unreadable
- Refuse a catalog whose needs are not a list of known needs
- An edit always clears the last test, and an overtaken test says so
- A late answer does not overwrite a newer connection test or window
- Keep the GitHub token on api.github.com and say GitHub's refusals as they are
- A run ended elsewhere redraws the panel shown
- A run from the panel leaves a form being typed as it is
- The register's redraw keeps the search too
- A resumed monitoring keeps its settings, and one the server stopped is not resumed
- Reactivating a stopped monitoring resumes it and its proof
- STS falls back to us-east-1, an unlocated bucket is unreadable, probes keep the guard
- Live AWS reads per review — protected resources, per-rule minimisation, least-privilege role
- The live AWS hint names the stack's RoleArn output
- Only the latest derogation load is kept
- The derogations landing during a search keep its focus, and are asked once
- A search field keeps its focus while its list redraws
- No autocapitalisation on connection fields
- Register the connection mode picker
- A webapp mends only revocations that have no date, not one made with no evaluator named
- A retired collector keeps its last real collection in view, and only a system stop says retired
- An automatic revocation is journaled, and a webapp's older revocations get their who and when at load
- A retirement reads nothing, so it keeps the last result; the stop is journaled and shown with its reason
- A derogation's revocation has its own who and when, the approval stays
- A collector retired from the catalog stops its monitoring and is told once
- A measure window closed while the server writes is not reopened
- An orphan collected proof is the people's, a stopped monitoring ages daily, and a reopened measure window keeps its caller waiting
- An aged-out stopped monitoring is an expired proof, and a copy or an import leaves the collected proofs behind
- The measure window reopens fresh after a monitoring change, and the screen review points
- A proposal names its collector only, the reason shows on hover
- A refused monitoring form says why next to its fields
- The catalog's data folder no longer shares its module's name
- Look again after a press, retry only a failed request, never keep a press that ended elsewhere
- A redraw lets a press finish and survives a removed field; an unreachable status is asked again, then said
- A field being typed in anywhere on the page defers the redraw
- The status never fails the load, a late answer never wins, a redraw waits for the field being typed in
- An unreadable expiry proves nothing, and the posture rounds half up like the screen
- Every panel asks for the status again, so a decision taken elsewhere shows
- The downloaded files have English names
- The whole prompt follows the language whatever its spelling
- The remaining texts held in one language are English
- The language of an answer is read whatever its spelling (ai)
- The last shared texts come from the dictionaries (front)
- Texts held in one language are English
- The shared widgets take their texts from the dictionaries (front)
- A language nobody chose is English (api)
- Digest e-mails use the words of the interface (api)
- Digest e-mails, sync errors and the default project name are written in English (api)
- The controls without a framework are named in both languages on the dashboard
- Generated texts use the words of the interface (api)
- Generated measures, findings and register checks are written in English (api)
- Module texts follow the interface language (dashboard)
- The error messages of every module are written in English (api)
- Filter pills are 36 px high under 768 px (frontend)
- Finding view target styled by shared classes (shared)
- Scope the date guard to its modal or form (frontend)
- Show a visible message under an invalid date entry (frontend)
- Keep the calendar open while it re-renders (frontend)

### Tests

- A resumed monitoring keeps its parameters
- A refused AssumeRole is never retried in us-east-1
- Every proof has a source the client cannot set
- The server computes the compliance status the screen and the posture read

## 1.3.0 — 2026-11-07

### Added

- API errors carry status, reason and the version-conflict marker; shared handlers for a refused project save or change (shared)
- Resolve the caller's role in a sibling module from Pilot (auth)
- Add require_edit_role for routes that create business objects (auth)

### Fixed

- An answer without a reason (empty body, proxy error page) says so instead of showing raw HTML (shared)
- A 400 is a refusal too, a 404 of a targeted change says its reason, a validation error is said field by field (shared)
- Keep an unfinished account deletion pending and retryable
- A refused save says the server's reason; only a version conflict shows the reload message; refused or failed changes shown in red (access,asset,audit,compliance,risk)
- The version-conflict 409 carries X-CT-Conflict: stale (asset,audit,compliance,risk)
- Bump Mako to 1.4.3 and setuptools to 84.1.0 (deps)
- Keep the directory source setting out of the dispatcher (frontend)
- Confirm a change of the directory source (frontend)
- Declare the finding view's default triage handler (frontend)
- Keep unchanged and read-only roles when clamping to Pilot, and re-ask for a newer token (auth)
- Accept only #rrggbb framework colours
- Restrict form targets to the origin in every module CSP (security)
- Declare each module's event handlers (frontend)
- Dispatch delegated events only to declared handlers (frontend)
- Serve the API docs only when ENABLE_API_DOCS is set (suite)
- Check the OIDC id_token issuer against OIDC_ISSUER when discovery omits it (auth)
- Apply ALLOWED_EMAIL_DOMAINS and list only approved accounts in the directory
- Lower module sessions to the roles Pilot currently grants (auth)
- Refuse project creation, import and duplication to read-only roles (projects)
- Authlib 1.9.1, pyasn1 0.6.5, dnspython 2.9.0 and joserfc 1.7.6 (deps)
- Pin certifi 2026.10.19 as a transitive in every module (deps)
- Certifi 2026.10.19, dropping the compromised emSign roots (deps)

### Changed

- Share the #rrggbb check of a colour read from data (frontend)

### Documentation

- A Watch scope owner is no longer a NOT NULL FK (shared)

### Tests

- The import's create branch is covered; fixtures match the route they simulate (access,asset,audit,compliance,risk)
- Refused saves go through the real entry points, read the body once, with real server messages (access,asset,audit,compliance,risk)

## 1.2.1 — 2026-10-23

### Fixed

- A composed character is dispatched once in the Firefox and Safari event order too (socle)
- A character composed with a dead key or an IME is dispatched once, complete (socle)

## 1.2.0 — 2026-10-20

### Added

- The AI assistant toggle and the module's AI provider in one section, fields usable once the assistant is on (settings)
- One Save button for every section, sections in an exclusive accordion, unsaved changes guarded (settings)
- Remove a provider's saved keys from the settings drawer (ai)
- The settings drawer lets a standalone module's admin set its AI provider, model and keys (ai)
- A standalone module runs its AI on its server, set by its admin; Pilot's in the suite (ai)
- The local account is shown fixed; without an identity provider the section says the module has one account (users)
- The module's key opens one local account, its admin; other accounts come from an identity provider (auth)
- One shared sign-in router for the nine backend modules — identity providers everywhere (auth)
- Users section in the settings of the backend modules (settings)
- User administration router for standalone modules — module roles, pending, disabled, last admin kept (users)
- Standalone accounts await approval, and their role is read from the module on every request (auth)
- Outbound proxy section in the settings of the backend modules (settings)
- The outbound proxy is settable in the module itself when Pilot is absent (proxy)
- SMTP settings in the standalone modules (shared)
- Redirect policy in the target dialog
- Export_proxy, for a proxy kept outside the proxy.* rows (Pilot's own) (shared)
- Distinguish "not assessed" from 0 in the criticality formula
- Refresh the AI model catalogue (ai)

### Fixed

- No multi-tenant Entra default — an unset tenant is empty, and the README says it is required (auth)
- A module menu opened before the module learns it is standalone is closed (chrome)
- A standalone module lists only itself in the module switcher (chrome)
- A given-up section drops its error; AI provider input typed while the assistant is off is discarded (settings)
- Every way out of the panel asks before unsaved edits go; one save at a time; a refused or declined change stays pending (settings)
- The module honours ALLOW_INSECURE_CUSTOM_LLM_ENDPOINT at call and at save (ai)
- AI settings are stored as they were checked (ai)
- Pilot's push is stored as Pilot checked it; a module admin's endpoint is checked as the call checks it; keys in clear without ENCRYPTION_KEY (ai)
- One email_verified rule for Google and OIDC; tests for OIDC and the account lock (auth)
- An address the identity provider has not verified is refused (auth)
- Only the key's own account is local; the key never revives an account; account creation serialised (auth)
- Every module's write journal records what a route says changed; one journal implementation
- A provider sign-in marks the account as the provider's; the token closes once such an admin exists (auth)
- A role change says what changed to the module's write journal (users)
- The last-admin guard locks the admin rows; one journal entry per change (users)
- A refused sign-in says why — awaiting approval, disabled, domain not allowed (login)
- Exact masking docstring; contract checks proxy_common never forces allow_private (proxy)
- Mask a token user name with an empty password, redact credentials in any case, contract reads the validator's AST (proxy)
- Mask a token-only proxy userinfo, keep credentials out of refusals, leave omitted fields as they are (proxy)
- The settings router reads proxy_common at call time (proxy)
- SMTP credentials from the environment never go to a host saved in the app (shared)
- SMTP host checked with ssrf_guard; an empty host clears the saved config (shared)
- SMTP settings help says what an empty host really does (shared)
- Honour hideAI in the managed settings drawer (shared)
- The custom LLM endpoint check follows the proxy, Watch's assistant reaches the custom LLM
- The AI agent reaches a custom LLM through the outbound proxy
- Status line errors are styled and stay long enough to read
- Pilot's proxy exempts every registry host once normalized, never '*' or a list, and the default modules even when the database is not ready
- A database not ready at start-up still leaves a readable NO_PROXY
- A database not ready at start-up still leaves a readable NO_PROXY (shared)
- A lowercase deployment proxy exempts the internal services too
- A lowercase deployment proxy exempts the internal services too (shared)
- An IPv6 range in the deployment's NO_PROXY is left out, it breaks httpx
- An IPv6 range in the deployment's NO_PROXY is left out, it breaks httpx (shared)
- APP_URL is not internal, a deployment's range is kept as written
- APP_URL is not internal, a deployment's range is kept as written (shared)
- The deployment's own proxy is the base Pilot overrides, never erased
- The deployment's own proxy is the base Pilot overrides, never erased (shared)
- A clear message for an IPv6 exception with a port
- A clear message for an IPv6 exception with a port (shared)
- Proxy exceptions take a port or an underscore, refuse ranges, log an unreadable one
- Proxy exceptions take a port or an underscore, refuse ranges, log an unreadable one (shared)
- Validate proxy exceptions, match ranges and wildcards, keep the deployment's NO_PROXY
- Validate proxy exceptions, match ranges and wildcards, keep the deployment's NO_PROXY (shared)
- Internal services bypass the pushed proxy, and an empty push clears a stale row
- Internal services bypass the pushed proxy, and an empty push clears a stale row (shared)
- Refuse a proxy value that is not one URL, and say when a stored one cannot be decrypted
- A proxy value is one URL, and an unreadable one is not announced restored (shared)
- Keep the pushed proxy across restarts, and let Pilot clear it
- Store the outbound proxy pushed by Pilot and restore it at start-up (shared)
- Store the custom LLM label sent with the AI keys (ai)
- Tolerate only the missing suite-only file
- Start without the suite-only routes
- Position the search-select dropdown fixed so it clears the modal footer
- Reposition modal dropdowns on scroll; drop audit webapp orphan (ui)
- Actions filter, project form and action modal UX
- Distinguish the most-severe level from the next on charts (ui)
- Remove a connector's dashboard footprint when its config is cleared

### Changed

- The region check at save reuses _safe_bedrock_region (ai)
- One proxy URL validator in proxy_common, shared by the internal routes and Pilot (proxy)
- Drop pushed_proxy, the scanners no longer need it
- Drop pushed_proxy, the scanners no longer need it (shared)
- Drop bypasses_proxy, and read the deployment's NO_PROXY at start-up in the test
- Drop bypasses_proxy, only the scanners would use it (shared)
- Back the search-select with the socle ref-select

### Documentation

- What the shared token allows, translated refusals in the users section (users)

### Tests

- Every proxy_common copy, Pilot's included, passes allow_private on to ssrf_guard (contracts)
- Proxy exception refusals name the entry at fault
- A database not ready at start-up leaves a readable NO_PROXY, external URLs are not internal
- A restart starts from the stored rows, a lowercase deployment proxy exempts the internal services
- An IPv6 range in the deployment's NO_PROXY is left out, logged
- APP_URL is not internal, a deployment's range is kept, the shell's proxy never leaks in
- The deployment's own proxy is the base Pilot overrides, http_proxy covered too
- Proxy exceptions with a port or an underscore are kept, ranges are refused, an unreadable one is logged
- Proxy exceptions are validated, matched with ranges and wildcards, and the deployment's kept
- Internal services bypass the pushed proxy, a stale row clears, logs hold the host only
- A proxy value is one URL, and an unreadable one is not announced restored
- The pushed proxy is stored, restored at start-up and clearable

### Maintenance

- Proxy_common gains export_proxy (unused here)

## 1.1.2 — 2026-10-05

### Maintenance

- `constraints.txt` no longer pins semgrep (dropped with the AppSec Opengrep migration); the image content is unchanged.

## 1.1.1 — 2026-10-03

### Maintenance

- `constraints.txt` pins semgrep 1.179.0 and `tests/check-deps-drift.sh` no longer carries a PyJWT exception; the image content is unchanged.

## 1.1.0 — 2026-10-03

### Added

- Non-conformity and derogation register: declare a non-conformity on one or several items, carry its remediation with corrective measures, or grant a time-boxed derogation; a derogation never counts as compliant.
- Register actions follow the module role and the projects the user may read; a read-only account writes nothing.
- Linked measures show their status, open for editing from the record, and must be done before the record closes.
- A framework the organisation creates is a framework like the others: listed, adoptable on import, deletable.

### Fixed

- A deleted framework stops being listed as active; renaming a framework id keeps its data.
- Creating an internal control works when the framework is already active; the internal-controls framework cannot be deleted.
- A deep-linked requirement keeps its highlight across re-renders.
- Forms lay out on the shared form grid and collapse to one column below 768 px; checkboxes sit on the line of their label.
- Muted text keeps AA contrast on every background; one shared signed-in user block in the toolbar.
- Picking a person closes the result list.
- Security updates: PyJWT 2.15.0 (GHSA-42vr-xj54-vc7v), anyio 4.14.2 (GHSA-82r6-8w77-94w6).

### Changed

- The image installs a complete dependency lock with hashes (`requirements-lock.txt`), transitive dependencies included; the unit tests run on that same lock.

### Documentation

- Comments and documentation point only at files shipped in this repository.
