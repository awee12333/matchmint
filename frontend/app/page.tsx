export default function Home() {
  return (
    <main className="container mx-auto px-4 py-8">
      <header className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold bg-gradient-to-r from-pink-500 to-pink-300 bg-clip-text text-transparent">
          MatchMint
        </h1>
        <div className="flex gap-2">
          <span className="badge bg-pink-700 text-white px-3 py-1 rounded-full text-xs font-semibold">
            GAMEFI
          </span>
          <span className="badge bg-slate-700 text-white px-3 py-1 rounded-full text-xs font-semibold">
            5 AGENTS
          </span>
        </div>
      </header>

      {/* KPI Grid */}
      <section className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
        <div className="bg-slate-800 rounded-xl p-6 border border-slate-700 hover:border-pink-500 transition">
          <p className="text-xs text-slate-400 uppercase tracking-wider">Avg Fairness</p>
          <p className="text-3xl font-bold text-pink-500 mt-2">0.87</p>
          <p className="text-xs text-emerald-400 mt-1">↑ 12% vs last week</p>
        </div>
        <div className="bg-slate-800 rounded-xl p-6 border border-slate-700 hover:border-pink-500 transition">
          <p className="text-xs text-slate-400 uppercase tracking-wider">Matches Analyzed</p>
          <p className="text-3xl font-bold mt-2">1,247</p>
          <p className="text-xs text-emerald-400 mt-1">↑ 8% daily</p>
        </div>
        <div className="bg-slate-800 rounded-xl p-6 border border-slate-700 hover:border-pink-500 transition">
          <p className="text-xs text-slate-400 uppercase tracking-wider">Smurfs Detected</p>
          <p className="text-3xl font-bold text-amber-400 mt-2">23</p>
          <p className="text-xs text-red-400 mt-1">↑ 3 today</p>
        </div>
        <div className="bg-slate-800 rounded-xl p-6 border border-slate-700 hover:border-pink-500 transition">
          <p className="text-xs text-slate-400 uppercase tracking-wider">Tokens Used (24h)</p>
          <p className="text-3xl font-bold text-emerald-400 mt-2">8.2M</p>
          <p className="text-xs text-slate-400 mt-1">MiMo API</p>
        </div>
      </section>

      {/* Pipeline Visualization */}
      <section className="bg-slate-800 rounded-xl p-6 border border-slate-700 mb-8">
        <h2 className="text-lg font-bold mb-4">⚡ Agent Pipeline</h2>
        <div className="flex items-center gap-3 flex-wrap justify-center">
          <div className="bg-slate-900 border-2 border-pink-500 rounded-lg p-4 text-center min-w-[140px]">
            <p className="text-sm font-semibold">Player Profiler</p>
            <p className="text-xs text-slate-400">deterministic</p>
          </div>
          <span className="text-slate-500 text-xl">→</span>
          <div className="border border-dashed border-amber-400 rounded-lg p-3 flex flex-col gap-2">
            <p className="text-xs text-amber-400 font-semibold">⚡ PARALLEL</p>
            <div className="bg-slate-900 border border-amber-400 rounded-lg p-3 text-center">
              <p className="text-sm font-semibold">ELO Calculator</p>
              <p className="text-xs text-slate-400">mimo-v2.5</p>
            </div>
            <div className="bg-slate-900 border border-amber-400 rounded-lg p-3 text-center">
              <p className="text-sm font-semibold">Reward Tuner</p>
              <p className="text-xs text-slate-400">mimo-v2.5</p>
            </div>
          </div>
          <span className="text-slate-500 text-xl">→</span>
          <div className="bg-slate-900 border-2 border-pink-500 rounded-lg p-4 text-center min-w-[140px]">
            <p className="text-sm font-semibold">Fairness Auditor</p>
            <p className="text-xs text-slate-400">mimo-v2.5pro</p>
          </div>
          <span className="text-slate-500 text-xl">→</span>
          <div className="bg-slate-900 border-2 border-pink-500 rounded-lg p-4 text-center min-w-[140px]">
            <p className="text-sm font-semibold">Match Reporter</p>
            <p className="text-xs text-slate-400">mimo-v2.5</p>
          </div>
        </div>
      </section>

      <footer className="text-center text-slate-500 text-sm mt-12">
        <p>MatchMint v1.0 — Powered by MiMo API • Built for the MiMo API Grant Program</p>
      </footer>
    </main>
  )
}
