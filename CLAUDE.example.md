# <Project name>

<One sentence: what this service does and who calls it.>

## Commands
- Install: `npm ci`
- Dev: `npm run dev`
- Typecheck: `npm run typecheck`
- Lint: `npm run lint` (autofix: `npm run lint -- --fix`)
- Test all: `npm test` · one file: `npx vitest run path/to/file.test.ts`
- Build: `npm run build`

Run typecheck, lint and the affected tests before saying a change is done.

## Layout
- `src/` application code; entry point `src/index.ts`
- `src/routes/` HTTP handlers (thin: validate, call a service, map errors)
- `src/services/` business logic, no framework imports
- `src/db/` data access; migrations in `migrations/`
- `test/` integration tests; unit tests sit next to the code as `*.test.ts`

## Rules
- TypeScript strict mode. No `any`; use `unknown` and narrow.
- Validate all external input with zod schemas in `src/schemas/`.
- Errors: throw typed errors from `src/errors.ts`; never swallow an error silently.
- Use the logger in `src/log.ts`, never `console.log`. Never log tokens, passwords or personal data.
- No new runtime dependency without asking first.
- Config comes from env vars read once in `src/config.ts`.

## Don't touch
- `migrations/` already applied (add a new migration instead)
- `.env*`, lockfile edits by hand, CI workflows

## Git
- Branch from `main` as `<type>/<short-name>`; Conventional Commits (`feat:`, `fix:` ...).
- Never commit to `main` directly or force-push shared branches.
