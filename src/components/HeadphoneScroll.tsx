"use client";

import React, { useEffect, useRef, useState } from "react";
import { useScroll, useTransform, motion, useMotionValueEvent } from "framer-motion";

interface HeadphoneScrollProps {
  frameCount: number;
}

export default function HeadphoneScroll({ frameCount }: HeadphoneScrollProps) {
  const containerRef = useRef<HTMLDivElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const [images, setImages] = useState<(HTMLImageElement | null)[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  const { scrollYProgress } = useScroll({
    target: containerRef,
    offset: ["start start", "end end"],
  });

  const frameIndex = useTransform(scrollYProgress, [0, 1], [0, frameCount - 1]);

  // Preload images or generate placeholders if not found
  useEffect(() => {
    const loadedImages: (HTMLImageElement | null)[] = new Array(frameCount).fill(null);
    let loadedCount = 0;

    const checkComplete = () => {
      loadedCount++;
      if (loadedCount === frameCount) {
        setIsLoading(false);
      }
    };

    for (let i = 0; i < frameCount; i++) {
      const img = new Image();
      img.src = `/frames/frame_${i}_delay-0.04s.webp`;
      img.onload = () => {
        loadedImages[i] = img;
        checkComplete();
      };
      img.onerror = () => {
        // If image fails, we keep it null but still count it for loading completion
        checkComplete();
      };
    }
    setImages(loadedImages);
  }, [frameCount]);

  // Draw to canvas
  const render = (index: number) => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const context = canvas.getContext("2d");
    if (!context) return;

    context.clearRect(0, 0, canvas.width, canvas.height);

    if (images[index]) {
      const img = images[index]!;
      const ratio = Math.min(canvas.width / img.width, canvas.height / img.height);
      const x = (canvas.width - img.width * ratio) / 2;
      const y = (canvas.height - img.height * ratio) / 2;
      context.drawImage(img, x, y, img.width * ratio, img.height * ratio);
    } else {
      // Placeholder drawing if image is missing
      context.fillStyle = "#111";
      context.beginPath();
      context.arc(canvas.width / 2, canvas.height / 2, 200 + (index * 2), 0, Math.PI * 2);
      context.strokeStyle = `hsl(${(index / frameCount) * 360}, 50%, 50%)`;
      context.lineWidth = 10;
      context.stroke();
      
      context.fillStyle = "white";
      context.font = "24px Inter";
      context.textAlign = "center";
      context.fillText(`[FRAME ${index}] - DROP IMAGES IN /public/frames/`, canvas.width / 2, canvas.height / 2 + 300);
    }
  };

  useMotionValueEvent(frameIndex, "change", (latest) => {
    render(Math.round(latest));
  });

  // Initial render when loading state changes
  useEffect(() => {
    if (!isLoading) {
      render(0);
    }
  }, [isLoading]);

  // Handle window resize
  useEffect(() => {
    const handleResize = () => {
      if (canvasRef.current) {
        canvasRef.current.width = window.innerWidth * window.devicePixelRatio;
        canvasRef.current.height = window.innerHeight * window.devicePixelRatio;
        render(Math.round(frameIndex.get()));
      }
    };

    window.addEventListener("resize", handleResize);
    handleResize();
    return () => window.removeEventListener("resize", handleResize);
  }, [isLoading]);

  return (
    <div ref={containerRef} className="relative h-[400vh] bg-[#050505]">
      <div className="sticky top-0 flex h-screen w-full items-center justify-center overflow-hidden">
        {isLoading && (
          <div className="absolute inset-0 flex items-center justify-center bg-[#050505] z-50">
            <div className="text-white/60 text-sm font-light tracking-widest animate-pulse uppercase">
              Initializing iPhone Experience...
            </div>
          </div>
        )}
        <canvas
          ref={canvasRef}
          className="h-full w-full object-contain"
          style={{ width: '100%', height: '100%' }}
        />
        
        {/* Overlays */}
        <div className="absolute inset-0 pointer-events-none flex flex-col items-center justify-center px-6">
          <motion.div
            style={{ 
              opacity: useTransform(scrollYProgress, [0, 0.05, 0.15, 0.2], [0, 1, 1, 0]),
              y: useTransform(scrollYProgress, [0, 0.2], [20, -20])
            }}
            className="text-center"
          >
            <h1 className="text-6xl md:text-9xl font-bold tracking-tighter text-white">
              iPhone 16 Pro.
            </h1>
            <p className="mt-4 text-xl md:text-2xl text-white/40 font-light tracking-widest uppercase">
              Designed for Apple Intelligence.
            </p>
          </motion.div>

          <motion.div
            style={{ 
              opacity: useTransform(scrollYProgress, [0.25, 0.3, 0.4, 0.45], [0, 1, 1, 0]),
              x: useTransform(scrollYProgress, [0.25, 0.45], [-20, 20])
            }}
            className="absolute left-6 md:left-20 max-w-lg"
          >
            <h2 className="text-4xl md:text-6xl font-bold tracking-tighter text-white">
              Titanium. Strong. Light. Pro.
            </h2>
            <p className="mt-6 text-lg md:text-xl text-white/60 font-light leading-relaxed">
              A Pro Fusion camera system. The A19 Pro chip. And the best battery life ever on iPhone.
            </p>
          </motion.div>

          <motion.div
            style={{ 
              opacity: useTransform(scrollYProgress, [0.55, 0.6, 0.7, 0.75], [0, 1, 1, 0]),
              x: useTransform(scrollYProgress, [0.55, 0.75], [20, -20])
            }}
            className="absolute right-6 md:right-20 max-w-lg text-right"
          >
            <h2 className="text-4xl md:text-6xl font-bold tracking-tighter text-white">
              A19 Pro chip.
            </h2>
            <p className="mt-6 text-lg md:text-xl text-white/60 font-light leading-relaxed">
              Incredibly efficient, delivering remarkable battery life and powering advanced Apple Intelligence.
            </p>
          </motion.div>

          <motion.div
            style={{ 
              opacity: useTransform(scrollYProgress, [0.85, 0.9, 1], [0, 1, 1]),
              scale: useTransform(scrollYProgress, [0.85, 1], [0.9, 1])
            }}
            className="text-center"
          >
            <h2 className="text-5xl md:text-8xl font-bold tracking-tighter text-white">
              Hello, Apple Intelligence.
            </h2>
            <div className="mt-12 flex flex-col items-center gap-4">
              <button className="px-12 py-5 bg-[#0071E3] text-white font-bold rounded-full hover:scale-105 transition-transform text-lg pointer-events-auto">
                BUY NOW
              </button>
              <p className="text-white/40 text-sm tracking-[0.2em] uppercase mt-4">
                Available at the Apple Store
              </p>
            </div>
          </motion.div>
        </div>

        {/* Scroll Indicator */}
        <motion.div 
          style={{ opacity: useTransform(scrollYProgress, [0, 0.05], [1, 0]) }}
          className="absolute bottom-10 left-1/2 -translate-x-1/2 flex flex-col items-center gap-2"
        >
          <div className="w-[1px] h-12 bg-gradient-to-b from-white/0 via-white/50 to-white/0" />
          <p className="text-[10px] text-white/30 tracking-[0.3em] uppercase">Scroll</p>
        </motion.div>
      </div>
    </div>
  );
}
