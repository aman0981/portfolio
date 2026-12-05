import type { CSSProperties } from "react";

/**
 * Hero backdrop — a quiet layer: a subtle dotted grid, a field of faint skill
 * words that drift gently out of sync (desktop only, and frozen static under
 * prefers-reduced-motion via the global rule in globals.css), and a soft fade
 * into the page background. No colour blobs, no glow — the chrome stays quiet
 * and the left-hand copy stays readable.
 */

type FloatWord = { t: string; pos: string; vars: Record<string, string> };

// `pos` = Tailwind position + size + colour/opacity. `vars` drive `.hero-word`
// (rotation stays fixed; only translate animates). Negative delays desync them.
const WORDS: FloatWord[] = [
  // Left — behind the copy, lowest opacity so the headline stays crisp
  { t: "PYTHON", pos: "left-[1%] top-[16%] text-6xl text-fg/[0.05]", vars: { "--rot": "-3deg", "--fx": "6px", "--fy": "-16px", "--dur": "13s", "--delay": "0s" } },
  { t: "PYSPARK", pos: "left-[2%] top-[45%] text-5xl text-accent/[0.05]", vars: { "--rot": "0deg", "--fx": "-5px", "--fy": "-12px", "--dur": "16s", "--delay": "-4s" } },
  { t: "ETL", pos: "left-[5%] top-[72%] text-5xl text-fg/[0.045]", vars: { "--rot": "-2deg", "--fx": "4px", "--fy": "-18px", "--dur": "11s", "--delay": "-7s" } },
  // Right / centre — around the portrait, a touch more present
  { t: "BEDROCK", pos: "right-[30%] top-[12%] text-5xl text-accent/[0.07]", vars: { "--rot": "3deg", "--fx": "-6px", "--fy": "-14px", "--dur": "14s", "--delay": "-2s" } },
  { t: "LLM", pos: "right-[6%] top-[19%] text-6xl text-fg/[0.06]", vars: { "--rot": "-4deg", "--fx": "5px", "--fy": "-20px", "--dur": "12s", "--delay": "-9s" } },
  { t: "RAG", pos: "right-[15%] top-[52%] text-5xl text-accent/[0.08]", vars: { "--rot": "-6deg", "--fx": "-4px", "--fy": "-12px", "--dur": "15s", "--delay": "-5s" } },
  { t: "MCP", pos: "right-[4%] top-[66%] text-5xl text-fg/[0.055]", vars: { "--rot": "2deg", "--fx": "6px", "--fy": "-16px", "--dur": "10s", "--delay": "-3s" } },
  { t: "AGENTS", pos: "right-[26%] top-[80%] text-4xl text-fg/[0.05]", vars: { "--rot": "-3deg", "--fx": "-5px", "--fy": "-14px", "--dur": "13.5s", "--delay": "-6s" } },
  { t: "FASTAPI", pos: "right-[41%] top-[38%] text-4xl text-accent/[0.05]", vars: { "--rot": "4deg", "--fx": "5px", "--fy": "-13px", "--dur": "16s", "--delay": "-11s" } },
];

export function HeroBackdrop() {
  return (
    <div
      aria-hidden="true"
      className="pointer-events-none absolute inset-0 -z-10 overflow-hidden"
    >
      <div className="bg-grid absolute inset-0 opacity-40 [mask-image:radial-gradient(ellipse_90%_70%_at_50%_35%,black,transparent)]" />

      <div className="absolute inset-0 hidden md:block">
        {WORDS.map((w) => (
          <span
            key={w.t}
            className={`hero-word absolute select-none font-mono font-semibold tracking-tight ${w.pos}`}
            style={w.vars as CSSProperties}
          >
            {w.t}
          </span>
        ))}
      </div>

      <div className="absolute inset-x-0 bottom-0 h-40 bg-gradient-to-b from-transparent to-bg" />
    </div>
  );
}
