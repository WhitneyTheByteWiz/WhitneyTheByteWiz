import Link from "next/link";

export default function NotFound() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center bg-gradient-to-b from-slate-900 to-slate-950 p-6 text-slate-100">
      <div className="text-center max-w-md">
        <h1 className="text-6xl font-mono font-bold mb-2 tracking-tighter">404</h1>
        <p className="text-lg mb-6 opacity-70">
          Nothing here — the swarm hasn’t built this page yet.
        </p>
        <Link
          href="/"
          className="inline-flex items-center gap-2 px-4 py-2 bg-amber-500 hover:bg-amber-400 text-slate-900 font-medium rounded-lg transition-colors"
        >
          ← Back to the hive
        </Link>
      </div>
    </main>
  );
}
