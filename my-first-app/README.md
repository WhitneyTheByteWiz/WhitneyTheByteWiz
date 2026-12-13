# My First App

Next.js 16 + AI SDK application with chat, task management, and progress tracking.

## Stack

- Next.js 16 (App Router, Turbopack)
- React 19
- AI SDK v4 + OpenAI
- Better Auth
- Drizzle ORM
- Tailwind CSS v4
- Biome (lint + format)

## Scripts

| Script | What it does |
|--------|--------------|
| `npm run dev` | Start dev server with Turbopack |
| `npm run build` | Production build |
| `npm run start` | Start production server |
| `npm run lint` | Biome check with auto-fix |
| `npm run format` | Biome format |
| `npm run db:push` | Push Drizzle schema to database |
| `npm run db:studio` | Open Drizzle Studio |

## Environment

Copy `.env.example` to `.env.local` and fill in the values:

```
DATABASE_URL=postgresql://...
BETTER_AUTH_SECRET=...
BETTER_AUTH_URL=http://localhost:3000
DEEPGRAM_API_KEY=...
NEXT_PUBLIC_APP_URL=http://localhost:3000
```

OPENAI_API_KEY is also required by `@ai-sdk/openai`.

## Project structure

```
src/
  app/              Next.js App Router pages and route handlers
  components/       React components (AI chat, task list, UI)
  db/               Drizzle schema
  lib/              AI core, auth client, DB client, utils
  env.ts            Typed environment variables (@t3-oss/env-nextjs)
```

## License

MIT
