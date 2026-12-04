import { HeroParticles } from "./HeroParticles";

/**
 * Hero backdrop — a quiet layer: a subtle dotted grid masked to the centre, a
 * lightweight drifting-particle field masked to the right (behind the portrait,
 * never over the left copy), and a soft fade into the page background at the
 * bottom. No colour blobs, no floating words — the chrome stays quiet.
 */
export function HeroBackdrop() {
  return (
    <div
      aria-hidden="true"
      className="pointer-events-none absolute inset-0 -z-10 overflow-hidden"
    >
      <div className="bg-grid absolute inset-0 opacity-40 [mask-image:radial-gradient(ellipse_90%_70%_at_50%_35%,black,transparent)]" />
      <div className="absolute inset-0 opacity-60 [mask-image:radial-gradient(ellipse_78%_82%_at_64%_42%,black_42%,transparent_84%)]">
        <HeroParticles />
      </div>
      <div className="absolute inset-x-0 bottom-0 h-40 bg-gradient-to-b from-transparent to-bg" />
    </div>
  );
}
