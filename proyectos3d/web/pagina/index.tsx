import { createFileRoute } from "@tanstack/react-router";
import { useEffect, useRef } from "react";
import cuerpo from "../pagina/cuerpo.html?raw";
import estilo from "../pagina/estilo.css?raw";
// @ts-ignore
import arranca from "../pagina/epica.js";

export const Route = createFileRoute("/")({
  head: () => ({
    links: [
      { rel: "preconnect", href: "https://fonts.gstatic.com", crossOrigin: "anonymous" },
      { rel: "stylesheet", href: "https://fonts.googleapis.com/css2?family=Gloock&family=Instrument+Sans:wght@400;500;600&display=swap" },
    ],
  }),
  component: Index,
});

const HTML = { __html: `<style>${estilo}</style>${cuerpo}` };

function Index() {
  const raiz = useRef<HTMLDivElement>(null);
  useEffect(() => arranca(raiz.current), []);
  return <div className="mg" ref={raiz} dangerouslySetInnerHTML={HTML} />;
}
