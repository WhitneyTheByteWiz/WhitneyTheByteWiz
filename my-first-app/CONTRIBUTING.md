# Contributing to My First App

Next.js 16 + AI SDK application with chat, task management, and progress tracking.

## Setup

```bash
git clone https://github.com/WhitneyTheByteWiz/my-first-app.git
cd my-first-app
npm install
cp .env.example .env.local
# Fill in .env.local with your values
npm run dev
```

## Scripts

| Script | What it does |
|--------|--------------|
| `npm run dev` | Start dev server with Turbopack |
| `npm run build` | Production build |
| `npm run lint` | Biome check with auto-fix |
| `npm run format` | Biome format |

## Commit style

Use conventional commits:

```
fix(ui): handle empty task list
feat(api): add task priority filter
docs(readme): add contributing section
```

## License

MIT
