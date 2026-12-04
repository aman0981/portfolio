"use client";

import { useEffect, useRef } from "react";

/**
 * Lightweight hero particle field — a slowly-rotating sphere of small teal
 * points with gentle pointer parallax, drawn on a 2D <canvas> (no three.js).
 * The canvas always mounts but only animates on capable desktops; it pauses
 * off-screen and stays blank under reduced motion / on mobile / low core counts.
 */
const COUNT = 2000;
const TEAL = "#2dd4bf";

function makeSphere(n: number): Float32Array {
  const pts = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) {
    const x = Math.random() * 2 - 1;
    const y = Math.random() * 2 - 1;
    const z = Math.random() * 2 - 1;
    const d = Math.hypot(x, y, z) || 1;
    const r = 0.85 + Math.random() * 0.15; // thin shell → a little depth variance
    pts[i * 3] = (x / d) * r;
    pts[i * 3 + 1] = (y / d) * r;
    pts[i * 3 + 2] = (z / d) * r;
  }
  return pts;
}

export function HeroParticles() {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const wide = window.matchMedia("(min-width: 768px)").matches;
    const cores = navigator.hardwareConcurrency ?? 4;
    if (reduce || !wide || cores < 4) return; // stay blank on incapable devices

    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const pts = makeSphere(COUNT);
    const dpr = Math.min(window.devicePixelRatio || 1, 2);

    let w = 1;
    let h = 1;
    const resize = () => {
      const parent = canvas.parentElement;
      const rect = (parent ?? canvas).getBoundingClientRect();
      w = Math.max(1, Math.floor(rect.width));
      h = Math.max(1, Math.floor(rect.height));
      canvas.width = Math.floor(w * dpr);
      canvas.height = Math.floor(h * dpr);
      canvas.style.width = `${w}px`;
      canvas.style.height = `${h}px`;
    };
    resize();
    window.addEventListener("resize", resize);

    let px = 0;
    let py = 0;
    const onPointer = (e: PointerEvent) => {
      px = (e.clientX / window.innerWidth) * 2 - 1;
      py = (e.clientY / window.innerHeight) * 2 - 1;
    };
    window.addEventListener("pointermove", onPointer, { passive: true });

    let visible = true;
    const io = new IntersectionObserver(
      ([entry]) => {
        visible = entry.isIntersecting;
      },
      { threshold: 0.01 },
    );
    io.observe(canvas);

    let ry = 0;
    let rx = 0;
    let cx = 0;
    let cy = 0;
    let raf = 0;
    let last = performance.now();

    const frame = (now: number) => {
      raf = requestAnimationFrame(frame);
      const dt = Math.min(0.05, (now - last) / 1000);
      last = now;
      if (!visible) return;

      ry += dt * 0.12; // slow constant drift
      rx -= dt * 0.045;
      cx += (px - cx) * 0.04; // eased pointer parallax
      cy += (py - cy) * 0.04;

      const cosY = Math.cos(ry);
      const sinY = Math.sin(ry);
      const cosX = Math.cos(rx + cy * 0.25);
      const sinX = Math.sin(rx + cy * 0.25);

      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, w, h);

      const originX = w / 2 + cx * 18;
      const originY = h / 2 + cy * 12;
      const scale = Math.min(w, h) * 0.46;
      const persp = 2.6;

      ctx.fillStyle = TEAL;
      for (let i = 0; i < COUNT; i++) {
        const x = pts[i * 3];
        const y = pts[i * 3 + 1];
        const z = pts[i * 3 + 2];
        const x1 = x * cosY - z * sinY;
        const z1 = x * sinY + z * cosY;
        const y1 = y * cosX - z1 * sinX;
        const z2 = y * sinX + z1 * cosX;
        const depth = persp / (persp - z2);
        const sx = originX + x1 * scale * depth;
        const sy = originY + y1 * scale * depth;
        ctx.globalAlpha = Math.max(0, Math.min(1, (z2 + 1) / 2)) * 0.6 + 0.06;
        const size = depth > 1 ? 1.6 : 1.1;
        ctx.fillRect(sx, sy, size, size);
      }
      ctx.globalAlpha = 1;
    };
    raf = requestAnimationFrame(frame);

    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener("resize", resize);
      window.removeEventListener("pointermove", onPointer);
      io.disconnect();
    };
  }, []);

  return <canvas ref={canvasRef} aria-hidden="true" className="absolute inset-0 h-full w-full" />;
}
