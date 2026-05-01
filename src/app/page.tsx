import HeadphoneScroll from "@/components/HeadphoneScroll";

export default function Home() {
  return (
    <main className="min-h-screen bg-[#050505] selection:bg-white selection:text-black">
      {/* Hero / Start of Sequence */}
      <HeadphoneScroll frameCount={120} />
      
      {/* Footer / Extra Content */}
      <footer className="py-20 px-10 text-center border-t border-white/5">
        <p className="text-white/20 text-sm font-light tracking-widest uppercase">
          &copy; 2024 Apple Inc. ALL RIGHTS RESERVED.
        </p>
      </footer>
    </main>
  );
}
