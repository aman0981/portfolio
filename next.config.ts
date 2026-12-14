import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // The Vercel multi-service deployment (vercel.json `services`) does not provision
  // the /_next/image optimizer route, so next/image's optimized URLs 404. Serve the
  // images directly from /public instead (they're already sized by scripts/optimize).
  images: {
    unoptimized: true,
  },
};

export default nextConfig;
