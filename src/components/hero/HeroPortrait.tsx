import Image from "next/image";
import { profile } from "@/lib/content";

/**
 * Hero portrait — one calm, well-lit card, the hero's single visual. No mouse
 * tilt, no accent glow, no floating words. The caller wraps it for a single
 * quiet entrance; depth comes from a soft neutral shadow and a hairline border.
 */
export function HeroPortrait() {
  return (
    <div className="relative aspect-[4/5] w-[18rem] overflow-hidden rounded-[1.75rem] border border-border-strong bg-elevated shadow-[0_30px_80px_-30px_rgba(0,0,0,0.85)] sm:w-[21rem]">
      <Image
        src={profile.headshot}
        alt="Aman Nikumb"
        fill
        priority
        sizes="(max-width: 640px) 18rem, 21rem"
        className="object-cover object-top"
      />
      <div className="absolute inset-x-0 bottom-0 h-24 bg-gradient-to-t from-bg/80 to-transparent" />
      <div className="absolute bottom-4 left-4 right-4 flex items-center justify-between rounded-xl border border-border-strong bg-bg/70 px-3 py-2 backdrop-blur-md">
        <span className="font-mono text-xs text-fg-2">{profile.location}</span>
        <span className="font-mono text-xs text-accent">{profile.yearsExperience} yrs</span>
      </div>
    </div>
  );
}
